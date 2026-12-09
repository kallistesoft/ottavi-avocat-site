<?php
/* Gift-voucher questionnaire (/bon-questionnaire/): emails the answers to Me Poughon and a confirmation to the recipient.
 *
 * Stores NOTHING: no database, no file with answers. Only anti-spam counters (salted hash of the IP) in the temp folder.
 * POST JSON from https://www.ottavilawfirm.com only:
 *   {"action": "token"}                                  → {"ok": true, "t", "s"}
 *   {"action": "send", "t", "s", "answers": {id: text}, "consent": true, "website": ""} → {"ok": true} or {"ok": false, "error"}
 * The questions come from api/audit-bon-data.php (generated from tools/bon-questions.json by tools/build.py).
 * PHP 7.4+, no Composer.
 */
declare(strict_types=1);

ini_set('display_errors', '0');
ini_set('log_errors', '0');
error_reporting(0);

define('BON_API', 1);
const AB_SITE = 'https://www.ottavilawfirm.com';
const AB_FROM = 'no-reply@ottavilawfirm.com';
const AB_FROM_NAME = 'Ottavi Law Firm';
const AB_LAWYER = 'contact@vpavocat.com';
const AB_MIN_SECONDS = 20;
const AB_MAX_SECONDS = 6 * 3600;
const AB_SENDS_PER_IP = 4;
const AB_TOKENS_PER_IP = 60;
const AB_SENDS_GLOBAL = 40;
const AB_WINDOW = 3600;

function ab_test_mode(): bool
{
    return PHP_SAPI === 'cli-server' && getenv('QP_LOCAL_TEST') === '1';
}

function ab_reply(array $data, int $status = 200): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data);
    exit;
}

function ab_fail(string $code, int $status = 400): void
{
    ab_reply(['ok' => false, 'error' => $code], $status);
}

function ab_secret(): string
{
    $file = __DIR__ . '/config.php';
    $cfg = is_file($file) ? include $file : [];
    $s = is_array($cfg) && isset($cfg['form_secret']) ? (string) $cfg['form_secret'] : '';
    return $s !== '' ? $s : hash('sha256', 'ab-local|' . __DIR__);
}

function ab_origin_ok(): bool
{
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    $referer = $_SERVER['HTTP_REFERER'] ?? '';
    if (ab_test_mode()) {
        foreach ([$origin, $referer] as $u) {
            if (preg_match('#^http://(localhost|127\.0\.0\.1)(:\d+)?(/|$)#', $u)) return true;
        }
    }
    if ($origin !== '' && $origin !== 'null') return $origin === AB_SITE;
    return strpos($referer, AB_SITE . '/') === 0;
}

function ab_rate(string $key, int $max, string $secret): bool
{
    $dir = rtrim(sys_get_temp_dir(), '/') . '/ottavi-ab-' . substr(hash('sha256', __DIR__), 0, 12);
    if (!is_dir($dir)) @mkdir($dir, 0700, true);
    if (!is_dir($dir) || !is_writable($dir)) return true;
    $now = time();
    foreach ((array) glob($dir . '/*.cnt') as $f) {
        if (is_string($f) && @filemtime($f) < $now - AB_WINDOW) @unlink($f);
    }
    $file = $dir . '/' . hash_hmac('sha256', $key, $secret) . '.cnt';
    $fp = @fopen($file, 'c+');
    @chmod($file, 0600);
    if (!$fp) return true;
    flock($fp, LOCK_EX);
    $raw = stream_get_contents($fp);
    $hits = array_filter(array_map('intval', explode(',', (string) $raw)), function ($t) use ($now) { return $t > $now - AB_WINDOW; });
    $ok = count($hits) < $max;
    if ($ok) $hits[] = $now;
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, implode(',', $hits));
    flock($fp, LOCK_UN);
    fclose($fp);
    return $ok;
}

function ab_clean_email($v): ?string
{
    if (!is_string($v)) return null;
    $v = trim($v);
    if ($v === '' || strlen($v) > 254 || preg_match('/[\r\n,;<>"]/', $v)) return null;
    return filter_var($v, FILTER_VALIDATE_EMAIL) !== false ? $v : null;
}

function ab_clean_text($v, int $max): ?string
{
    if (!is_string($v)) return null;
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]+/u', ' ', $v);
    if ($v === null) return null;
    $v = trim($v);
    if ($v === '' || preg_match_all('/./us', $v) > $max) return null;
    return $v;
}

function ab_visible(array $q, array $answers): bool
{
    if (!isset($q['showIf'])) return true;
    $v = $answers[$q['showIf']['id']] ?? null;
    return is_string($v) && in_array($v, $q['showIf']['in'], true);
}

/** Validates against the schema: every visible question answered, choices among the options, no unknown ids. */
function ab_clean_answers($in, array $schema): ?array
{
    if (!is_array($in)) return null;
    $qs = [];
    foreach ($schema['steps'] as $s) foreach ($s['questions'] as $q) $qs[$q['id']] = $q;
    foreach ($in as $id => $_) {
        if (!is_string($id) || !isset($qs[$id])) return null;
    }
    $out = [];
    foreach ($qs as $id => $q) {
        if (!ab_visible($q, $out)) continue;
        $v = $in[$id] ?? null;
        if ($q['type'] === 'choice') {
            if (!is_string($v) || !in_array($v, $q['options'], true)) return null;
        } elseif ($q['type'] === 'email') {
            $v = ab_clean_email($v);
            if ($v === null) return null;
        } else {
            $v = ab_clean_text($v, $q['type'] === 'textarea' ? 1500 : 300);
            if ($v === null) return null;
        }
        $out[$id] = $v;
    }
    return $out;
}

function ab_h(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function ab_mime_header(string $s): string
{
    if (!preg_match('/[^\x20-\x7E]/', $s)) return $s;
    $chunks = [];
    $cur = '';
    foreach (preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) as $ch) {
        if (strlen($cur . $ch) > 42) { $chunks[] = $cur; $cur = ''; }
        $cur .= $ch;
    }
    if ($cur !== '') $chunks[] = $cur;
    return implode("\r\n ", array_map(function ($c) { return '=?UTF-8?B?' . base64_encode($c) . '?='; }, $chunks));
}

function ab_send_mail(string $to, string $subject, string $text, string $html, string $replyTo): bool
{
    $boundary = 'ab-' . bin2hex(random_bytes(12));
    $headers = [
        'From: ' . AB_FROM_NAME . ' <' . AB_FROM . '>',
        'Reply-To: ' . $replyTo,
        'MIME-Version: 1.0',
        'Content-Type: multipart/alternative; boundary="' . $boundary . '"',
        'X-Auto-Response-Suppress: All',
    ];
    $body = "--$boundary\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
        . chunk_split(base64_encode($text), 76, "\r\n")
        . "--$boundary\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
        . chunk_split(base64_encode($html), 76, "\r\n")
        . "--$boundary--\r\n";
    $subj = ab_mime_header($subject);
    if (ab_test_mode()) {
        static $n = 0;
        $n++;
        $dir = getenv('QP_TEST_DIR') ?: sys_get_temp_dir();
        $base = rtrim($dir, '/') . '/bon-' . date('His') . '-' . $n . ($to === AB_LAWYER ? '-avocate' : '-client');
        file_put_contents($base . '.txt', "To: $to\nReply-To: $replyTo\nSubject: $subject\n\n" . $text);
        file_put_contents($base . '.html', $html);
        return getenv('QP_TEST_MAIL_FAIL') !== '1';
    }
    return mail($to, $subj, $body, implode("\r\n", $headers), '-f' . AB_FROM);
}

function ab_wrap(string $inner): string
{
    return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head>'
        . '<body style="margin:0;padding:0;background:#FAF7F2;font-family:Arial,Helvetica,sans-serif;color:#1F1A1C">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 12px">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:640px;background:#FFFFFF;border:1px solid #E6DED3;border-radius:12px;overflow:hidden">'
        . '<tr><td style="background:#1F1A1C;padding:20px 28px"><p style="margin:0;font-family:Georgia,serif;font-size:22px;color:#FFFFFF">Ottavi Law Firm</p>'
        . '<p style="margin:4px 0 0;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#D9B979">Avocate en immigration canadienne</p></td></tr>'
        . '<tr><td style="padding:28px">' . $inner . '</td></tr></table></td></tr></table></body></html>';
}

function ab_main(): void
{
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
        header('Allow: POST');
        ab_fail('method', 405);
    }
    if (!ab_origin_ok()) ab_fail('origin', 403);
    $raw = file_get_contents('php://input', false, null, 0, 32768);
    $in = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($in)) ab_fail('json');

    $secret = ab_secret();
    $ip = (string) ($_SERVER['REMOTE_ADDR'] ?? 'unknown');
    $action = $in['action'] ?? '';

    if ($action === 'token') {
        if (!ab_rate('token|' . $ip, AB_TOKENS_PER_IP, $secret)) ab_fail('rate', 429);
        $t = time();
        ab_reply(['ok' => true, 't' => $t, 's' => hash_hmac('sha256', 'ab|' . $t, $secret)]);
    }
    if ($action !== 'send') ab_fail('json');

    if (isset($in['website']) && $in['website'] !== '') ab_reply(['ok' => true]); // honeypot

    $t = $in['t'] ?? null;
    $s = $in['s'] ?? null;
    if (!is_int($t) || !is_string($s) || !hash_equals(hash_hmac('sha256', 'ab|' . $t, $secret), $s)) ab_fail('token');
    $age = time() - $t;
    if ($age < AB_MIN_SECONDS) ab_fail('too_fast');
    if ($age > AB_MAX_SECONDS) ab_fail('expired');
    if (($in['consent'] ?? false) !== true) ab_fail('consent');

    $schema = (function () { return include __DIR__ . '/audit-bon-data.php'; })();
    if (!is_array($schema)) ab_fail('server', 500);
    $answers = ab_clean_answers($in['answers'] ?? null, $schema);
    if ($answers === null) ab_fail('invalid');

    if (!ab_rate('send|' . $ip, AB_SENDS_PER_IP, $secret)) ab_fail('rate', 429);
    if (!ab_rate('send|all', AB_SENDS_GLOBAL, $secret)) ab_fail('rate', 429);

    $name = $answers['nom'];
    $mail = $answers['courriel'];

    // Her copy: every answer, in the questionnaire's order, grouped by step. Reply-To = the recipient.
    $t1 = ["Nouveau questionnaire d'audit (bon cadeau) reçu sur ottavilawfirm.com", '',
           'Réponses non conservées sur le site : ce courriel est la seule trace.', ''];
    $h1 = '<p style="margin:0 0 6px;font-weight:bold;font-size:16px">Nouveau questionnaire d\'audit (bon cadeau)</p>'
        . '<p style="margin:0 0 18px;font-size:13px;color:#6E6569">Réponses non conservées sur le site : ce courriel est la seule trace. Répondre à ce courriel écrit directement à ' . ab_h($name) . '.</p>';
    foreach ($schema['steps'] as $st) {
        $rows = '';
        $lines = [];
        foreach ($st['questions'] as $q) {
            if (!isset($answers[$q['id']])) continue;
            $lines[] = $q['label'] . "\n  → " . $answers[$q['id']];
            $rows .= '<tr><td style="padding:6px 0;border-bottom:1px solid #EFE8DD;font-size:14px;line-height:1.5"><span style="color:#6E6569">' . ab_h($q['label']) . '</span><br>'
                . '<strong>' . nl2br(ab_h($answers[$q['id']])) . '</strong></td></tr>';
        }
        $t1[] = mb_strtoupper($st["title"], "UTF-8");
        $t1[] = implode("\n", $lines);
        $t1[] = '';
        $h1 .= '<h2 style="margin:20px 0 6px;font-family:Georgia,serif;font-weight:normal;font-size:19px;color:#7F6128">' . ab_h($st['title']) . '</h2>'
            . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' . $rows . '</table>';
    }
    $subjectLawyer = '[Bon cadeau] Questionnaire d\'audit – ' . $name;
    if (!ab_send_mail(AB_LAWYER, $subjectLawyer, implode("\n", $t1), ab_wrap($h1), $mail)) ab_fail('send', 502);

    // Confirmation for the recipient (best effort: her copy is what matters).
    $txt = "Bonjour,\n\nJ'ai bien reçu vos réponses. J'analyse personnellement votre profil et vous recevrez votre audit écrit à cette adresse sous 48 heures ouvrables.\n\n"
        . "Pour toute question, répondez simplement à ce courriel.\n\nMe Vanessa Poughon\nAvocate en immigration canadienne · Ottavi Law Firm\n" . AB_SITE . "\n\n"
        . "--\nInformation générale, ne constitue pas un avis juridique. Vous recevez ce courriel parce que vous avez rempli le questionnaire de votre bon cadeau.\n";
    $htm = ab_wrap('<p style="margin:0 0 12px;font-size:16px;line-height:1.55">Bonjour,</p>'
        . '<p style="margin:0 0 12px;font-size:15px;line-height:1.6;color:#4D4549">J\'ai bien reçu vos réponses. J\'analyse personnellement votre profil et vous recevrez votre <strong>audit écrit</strong> à cette adresse sous <strong>48 heures ouvrables</strong>.</p>'
        . '<p style="margin:0 0 18px;font-size:15px;line-height:1.6;color:#4D4549">Pour toute question, répondez simplement à ce courriel.</p>'
        . '<p style="margin:0 0 18px;font-size:15px">Me Vanessa Poughon<br><span style="color:#6E6569">Avocate en immigration canadienne · Ottavi Law Firm</span></p>'
        . '<p style="margin:0;font-size:12.5px;line-height:1.55;color:#6E6569">Information générale, ne constitue pas un avis juridique. Vous recevez ce courriel parce que vous avez rempli le questionnaire de votre bon cadeau.</p>');
    ab_send_mail($mail, 'Vos réponses sont bien reçues – Audit Éclair', $txt, $htm, AB_LAWYER);

    ab_reply(['ok' => true]);
}

try {
    ab_main();
} catch (Throwable $e) {
    ab_fail('server', 500);
}
