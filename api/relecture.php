<?php
/* Request form of the Entrée express file review page (/relecture-dossier-entree-express/).
 *
 * Emails the request to Me Poughon (Reply-To = the visitor, so she answers with one tap) and sends the visitor a short
 * confirmation. Stores NOTHING: no database, no file with names or emails, no log. The only files written are anti-spam
 * counters in the server's temp folder, named by a salted hash of the IP address, deleted after 1 hour.
 *
 * POST JSON only, from https://www.ottavilawfirm.com:
 *   {"action": "token"}  → {"ok": true, "t": <time>, "s": <signature>} (asked when the page loads)
 *   {"action": "send", "t", "s", "name", "email", "people", "delay", "selfemp", "message", "consent", "website": ""}
 *                        → {"ok": true} or {"ok": false, "error": "<code>"}
 * Same protections as api/resultats.php: origin check, honeypot, signed timestamp, per-IP and global limits.
 * Settings (form_secret) come from api/config.php, written at deploy time. PHP 7.4+, no Composer.
 */
declare(strict_types=1);

ini_set('display_errors', '0');
ini_set('log_errors', '0');
error_reporting(0);

define('QP_API', 1);
const RV_SITE = 'https://www.ottavilawfirm.com';
const RV_FROM = 'no-reply@ottavilawfirm.com';
const RV_FROM_NAME = 'Ottavi Law Firm';
const RV_LAWYER = 'contact@vpavocat.com';
const RV_MIN_SECONDS = 6;
const RV_MAX_SECONDS = 6 * 3600;
const RV_SENDS_PER_IP = 4;      // per hour
const RV_TOKENS_PER_IP = 60;    // per hour
const RV_SENDS_GLOBAL = 30;     // per hour, all visitors together
const RV_WINDOW = 3600;

const RV_PEOPLE = ['1' => '1 personne', '2' => '2 personnes', '3' => '3 personnes', '4' => '4 personnes (2 adultes, 2 enfants)', '5' => '5 personnes ou plus'];
const RV_DELAY = ['u48' => 'Dans moins de 48 h', 'w1' => 'Dans 2 à 7 jours', 'later' => 'Plus tard', 'nsp' => 'Pas encore décidé'];
const RV_SELF = ['non' => 'Non', 'oui' => 'Oui', 'nsp' => 'Je ne sais pas'];

function rv_test_mode(): bool
{
    return PHP_SAPI === 'cli-server' && getenv('QP_LOCAL_TEST') === '1';
}

function rv_reply(array $data, int $status = 200): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data);
    exit;
}

function rv_fail(string $code, int $status = 400): void
{
    rv_reply(['ok' => false, 'error' => $code], $status);
}

function rv_secret(): string
{
    $file = __DIR__ . '/config.php';
    $cfg = is_file($file) ? include $file : [];
    $s = is_array($cfg) && isset($cfg['form_secret']) ? (string) $cfg['form_secret'] : '';
    return $s !== '' ? $s : hash('sha256', 'qp-local|' . __DIR__);
}

function rv_origin_ok(): bool
{
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    $referer = $_SERVER['HTTP_REFERER'] ?? '';
    if (rv_test_mode()) {
        foreach ([$origin, $referer] as $u) {
            if (preg_match('#^http://(localhost|127\.0\.0\.1)(:\d+)?(/|$)#', $u)) return true;
        }
    }
    if ($origin !== '' && $origin !== 'null') return $origin === RV_SITE;
    return strpos($referer, RV_SITE . '/') === 0;
}

function rv_rate(string $key, int $max, string $secret): bool
{
    $dir = rtrim(sys_get_temp_dir(), '/') . '/ottavi-rv-' . substr(hash('sha256', __DIR__), 0, 12);
    if (!is_dir($dir)) @mkdir($dir, 0700, true);
    if (!is_dir($dir) || !is_writable($dir)) return true; // never block real visitors because the temp folder is missing
    $now = time();
    foreach ((array) glob($dir . '/*.cnt') as $f) {
        if (is_string($f) && @filemtime($f) < $now - RV_WINDOW) @unlink($f);
    }
    $file = $dir . '/' . hash_hmac('sha256', $key, $secret) . '.cnt';
    $fp = @fopen($file, 'c+');
    @chmod($file, 0600);
    if (!$fp) return true;
    flock($fp, LOCK_EX);
    $raw = stream_get_contents($fp);
    $hits = array_filter(array_map('intval', explode(',', (string) $raw)), function ($t) use ($now) { return $t > $now - RV_WINDOW; });
    $ok = count($hits) < $max;
    if ($ok) $hits[] = $now;
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, implode(',', $hits));
    flock($fp, LOCK_UN);
    fclose($fp);
    return $ok;
}

function rv_clean_name($v): ?string
{
    if (!is_string($v)) return null;
    $v = trim(preg_replace('/\s+/u', ' ', $v) ?? '');
    if (!preg_match("/^\\p{L}[\\p{L}\\p{M} '’-]*$/u", $v)) return null;
    return preg_match_all('/./us', $v) > 60 ? null : $v;
}

function rv_clean_email($v): ?string
{
    if (!is_string($v)) return null;
    $v = trim($v);
    if ($v === '' || strlen($v) > 254 || preg_match('/[\r\n,;<>"]/', $v)) return null;
    return filter_var($v, FILTER_VALIDATE_EMAIL) !== false ? $v : null;
}

/** Free text: plain text only, at most 600 characters. Escaped again at output. */
function rv_clean_message($v): ?string
{
    if ($v === null || $v === '') return '';
    if (!is_string($v)) return null;
    $v = trim(strip_tags(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]+/u', ' ', $v) ?? ''));
    return preg_match_all('/./us', $v) > 600 ? null : $v;
}

function rv_h(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function rv_mime_header(string $s): string
{
    if (preg_match('/^[\x20-\x7E]*$/', $s)) return $s;
    $chunks = [];
    $cur = '';
    foreach (preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) as $ch) {
        if (strlen($cur . $ch) > 42) { $chunks[] = $cur; $cur = ''; }
        $cur .= $ch;
    }
    if ($cur !== '') $chunks[] = $cur;
    return implode("\r\n ", array_map(function ($c) { return '=?UTF-8?B?' . base64_encode($c) . '?='; }, $chunks));
}

function rv_send_mail(string $to, string $subject, string $text, string $html, string $replyTo): bool
{
    $boundary = 'rv-' . bin2hex(random_bytes(12));
    $headers = [
        'From: ' . RV_FROM_NAME . ' <' . RV_FROM . '>',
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
    if (rv_test_mode()) {
        static $n = 0;
        $n++;
        $dir = getenv('QP_TEST_DIR') ?: sys_get_temp_dir();
        file_put_contents(rtrim($dir, '/') . '/rv-' . $n . ($to === RV_LAWYER ? '-avocate' : '-visiteur') . '.txt',
            "To: $to\nReply-To: $replyTo\nSubject: $subject\n\n" . $text);
        return getenv('QP_TEST_MAIL_FAIL') !== '1';
    }
    return mail($to, rv_mime_header($subject), $body, implode("\r\n", $headers), '-f' . RV_FROM);
}

function rv_main(): void
{
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
        header('Allow: POST');
        rv_fail('method', 405);
    }
    if (!rv_origin_ok()) rv_fail('origin', 403);
    $raw = file_get_contents('php://input', false, null, 0, 8192);
    $in = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($in)) rv_fail('json');

    $secret = rv_secret();
    $ip = (string) ($_SERVER['REMOTE_ADDR'] ?? 'unknown');
    $action = $in['action'] ?? '';

    if ($action === 'token') {
        if (!rv_rate('token|' . $ip, RV_TOKENS_PER_IP, $secret)) rv_fail('rate', 429);
        $t = time();
        rv_reply(['ok' => true, 't' => $t, 's' => hash_hmac('sha256', 'rv|' . $t, $secret)]);
    }
    if ($action !== 'send') rv_fail('json');

    // Honeypot: a field people never see. Bots that fill it get a quiet « ok » and nothing is sent.
    if (isset($in['website']) && $in['website'] !== '') rv_reply(['ok' => true]);

    $t = $in['t'] ?? null;
    $s = $in['s'] ?? null;
    if (!is_int($t) || !is_string($s) || !hash_equals(hash_hmac('sha256', 'rv|' . $t, $secret), $s)) rv_fail('token');
    $age = time() - $t;
    if ($age < RV_MIN_SECONDS) rv_fail('too_fast');
    if ($age > RV_MAX_SECONDS) rv_fail('expired');

    $name = rv_clean_name($in['name'] ?? null);
    if ($name === null) rv_fail('name');
    $email = rv_clean_email($in['email'] ?? null);
    if ($email === null) rv_fail('email');
    $people = $in['people'] ?? '';
    $delay = $in['delay'] ?? '';
    $self = $in['selfemp'] ?? '';
    if (!is_string($people) || !isset(RV_PEOPLE[$people]) || !is_string($delay) || !isset(RV_DELAY[$delay]) || !is_string($self) || !isset(RV_SELF[$self])) rv_fail('invalid');
    $message = rv_clean_message($in['message'] ?? '');
    if ($message === null) rv_fail('message');
    if (($in['consent'] ?? false) !== true) rv_fail('consent');

    if (!rv_rate('send|' . $ip, RV_SENDS_PER_IP, $secret)) rv_fail('rate', 429);
    if (!rv_rate('send|all', RV_SENDS_GLOBAL, $secret)) rv_fail('rate', 429);

    // Her copy: what she needs, in French, with the urgency in the subject. Reply-To is the visitor.
    $urgent = $delay === 'u48' ? ' (URGENT)' : '';
    $lines = [
        'Prénom : ' . $name,
        'Courriel : ' . $email,
        'Personnes dans la demande : ' . RV_PEOPLE[$people],
        'Soumission prévue : ' . RV_DELAY[$delay],
        'Travail autonome dans la famille : ' . RV_SELF[$self],
    ];
    $text = "Nouvelle demande de relecture de dossier Entrée express (ottavilawfirm.com)\n\n" . implode("\n", $lines)
        . ($message !== '' ? "\n\nMessage :\n" . $message : '')
        . "\n\nRépondez à ce courriel : la réponse part directement au client.\nCes renseignements ne sont pas conservés sur le site.\n";
    $rows = '';
    foreach ($lines as $l) {
        [$k, $v] = explode(' : ', $l, 2);
        $rows .= '<tr><td style="padding:4px 16px 4px 0;color:#6E6569">' . rv_h($k) . '</td><td style="padding:4px 0"><strong>' . rv_h($v) . '</strong></td></tr>';
    }
    $html = '<div style="max-width:560px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1F1A1C">'
        . '<p style="margin:0 0 12px;font-weight:bold">Nouvelle demande de relecture de dossier Entrée express</p>'
        . '<table style="border-collapse:collapse">' . $rows . '</table>'
        . ($message !== '' ? '<p style="margin:14px 0 4px;color:#6E6569">Message :</p><p style="margin:0;white-space:pre-wrap">' . rv_h($message) . '</p>' : '')
        . '<p style="margin:16px 0 0;font-size:13px;color:#6E6569">Répondez à ce courriel : la réponse part directement au client. Ces renseignements ne sont pas conservés sur le site.</p></div>';
    if (!rv_send_mail(RV_LAWYER, '[Relecture] ' . $name . $urgent, $text, $html, $email)) rv_fail('send', 502);

    // Short confirmation to the visitor (a failure here never blocks the request, she already has it).
    $ctext = "Bonjour $name,\n\nJ'ai bien reçu votre demande de relecture de dossier Entrée express. Je vous réponds personnellement sous 24 h, avec l'entente à signer et le lien de paiement.\n\n"
        . "En attendant, merci de ne pas cliquer sur « soumettre » avant ma relecture.\n\nMe Vanessa POUGHON\nAvocate en immigration canadienne\nOttavi Law Firm\n"
        . RV_SITE . "\n\nInformation générale, ne constitue pas un avis juridique.\n";
    $chtml = '<div style="max-width:560px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1F1A1C">'
        . '<p>Bonjour ' . rv_h($name) . ',</p>'
        . '<p>J\'ai bien reçu votre demande de relecture de dossier Entrée express. Je vous réponds personnellement sous 24 h, avec l\'entente à signer et le lien de paiement.</p>'
        . '<p><strong>En attendant, merci de ne pas cliquer sur « soumettre » avant ma relecture.</strong></p>'
        . '<p>Me Vanessa POUGHON<br>Avocate en immigration canadienne<br>Ottavi Law Firm<br><a href="' . RV_SITE . '">ottavilawfirm.com</a></p>'
        . '<p style="font-size:13px;color:#6E6569">Information générale, ne constitue pas un avis juridique.</p></div>';
    rv_send_mail($email, 'Votre demande de relecture est bien reçue', $ctext, $chtml, RV_LAWYER);

    rv_reply(['ok' => true]);
}

try {
    rv_main();
} catch (Throwable $e) {
    rv_fail('server', 500);
}
