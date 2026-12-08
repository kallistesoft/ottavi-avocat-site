<?php
/* Free tool « Quel programme ? »: emails the results to the visitor who asks for it, with a copy to Me Poughon.
 *
 * Stores NOTHING about the visitor: no database, no file with answers, names or emails, no log. The only files written
 * are anti-spam counters in the server's temp folder, named by a salted hash of the IP address, deleted after 1 hour.
 *
 * POST JSON only, from https://www.ottavilawfirm.com:
 *   {"action": "token"}                       → {"ok": true, "t": <time>, "s": <signature>} (asked when the tool loads)
 *   {"action": "send", "t", "s", "lang", "name", "email", "consent_results", "consent_marketing",
 *    "pistes": [{"id", "why": [keys], "notes": [keys]}], "tips": [ids], "answers": {question id: code or [codes]},
 *    "website": ""}                           → {"ok": true} or {"ok": false, "error": "<code>"}
 * Every text in the email comes from api/programmes-data.php (generated from programmes.js by tools/build.py); the only
 * text taken from the visitor is the first name, checked and escaped.
 *
 * Settings come from api/config.php, written at deploy time by the GitHub workflow from repository secrets (never
 * committed): form_secret (HMAC key of the timestamp), systeme_api_key and systeme_tag_id (newsletter sign-up).
 * PHP 7.4+, no Composer.
 */
declare(strict_types=1);

ini_set('display_errors', '0');
ini_set('log_errors', '0');
error_reporting(0);

define('QP_API', 1);
const QP_SITE = 'https://www.ottavilawfirm.com';
const QP_FROM = 'no-reply@ottavilawfirm.com';
const QP_FROM_NAME = 'Ottavi Law Firm';
const QP_LAWYER = 'contact@vpavocat.com';
const QP_MIN_SECONDS = 10;          // between page load (token) and submit
const QP_MAX_SECONDS = 6 * 3600;    // token lifetime
const QP_SENDS_PER_IP = 5;          // per hour
const QP_TOKENS_PER_IP = 60;        // per hour
const QP_SENDS_GLOBAL = 40;         // per hour, all visitors together (the script can't become a spam relay)
const QP_WINDOW = 3600;

/* Local test mode: only with PHP's built-in server (`php -S`, SAPI "cli-server", never used by the hosting) AND the
 * environment variable QP_LOCAL_TEST=1. Emails are then written to files in QP_TEST_DIR instead of being sent, and the
 * systeme.io call is stubbed. */
function qp_test_mode(): bool
{
    return PHP_SAPI === 'cli-server' && getenv('QP_LOCAL_TEST') === '1';
}

function qp_reply(array $data, int $status = 200): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data);
    exit;
}

function qp_fail(string $code, int $status = 400): void
{
    qp_reply(['ok' => false, 'error' => $code], $status);
}

function qp_config(): array
{
    $file = __DIR__ . '/config.php';
    $cfg = is_file($file) ? include $file : [];
    return is_array($cfg) ? $cfg : [];
}

function qp_secret(array $cfg): string
{
    $s = isset($cfg['form_secret']) ? (string) $cfg['form_secret'] : '';
    // No config (local preview): a key tied to this folder, never used on the hosting where the workflow writes config.php.
    return $s !== '' ? $s : hash('sha256', 'qp-local|' . __DIR__);
}

/* ---------- Anti-abuse ---------- */

function qp_origin_ok(): bool
{
    $allowed = [QP_SITE];
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    $referer = $_SERVER['HTTP_REFERER'] ?? '';
    if (qp_test_mode()) {
        foreach ([$origin, $referer] as $u) {
            if (preg_match('#^http://(localhost|127\.0\.0\.1)(:\d+)?(/|$)#', $u)) return true;
        }
    }
    if ($origin !== '' && $origin !== 'null') return in_array($origin, $allowed, true);
    foreach ($allowed as $a) {
        if (strpos($referer, $a . '/') === 0) return true;
    }
    return false;
}

function qp_rl_dir(): string
{
    $dir = rtrim(sys_get_temp_dir(), '/') . '/ottavi-qp-' . substr(hash('sha256', __DIR__), 0, 12);
    if (!is_dir($dir)) @mkdir($dir, 0700, true);
    return $dir;
}

/* Counts one hit for `$key` in the last hour; false when over `$max`. Files older than the window are deleted. */
function qp_rate(string $key, int $max, string $secret): bool
{
    $dir = qp_rl_dir();
    if (!is_dir($dir) || !is_writable($dir)) return true; // never block real visitors because the temp folder is missing
    $now = time();
    foreach ((array) glob($dir . '/*.cnt') as $f) {
        if (is_string($f) && @filemtime($f) < $now - QP_WINDOW) @unlink($f);
    }
    $file = $dir . '/' . hash_hmac('sha256', $key, $secret) . '.cnt';
    $fp = @fopen($file, 'c+');
    @chmod($file, 0600);
    if (!$fp) return true;
    flock($fp, LOCK_EX);
    $raw = stream_get_contents($fp);
    $hits = array_filter(array_map('intval', explode(',', (string) $raw)), function ($t) use ($now) { return $t > $now - QP_WINDOW; });
    $ok = count($hits) < $max;
    if ($ok) $hits[] = $now;
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, implode(',', $hits));
    flock($fp, LOCK_UN);
    fclose($fp);
    return $ok;
}

function qp_ip(): string
{
    return (string) ($_SERVER['REMOTE_ADDR'] ?? 'unknown');
}

/* ---------- Input ---------- */

function qp_clean_name($v): ?string
{
    if (!is_string($v)) return null;
    $v = strip_tags($v);
    $v = preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v);
    if ($v === null) return null;
    $v = trim(preg_replace('/\s+/u', ' ', $v) ?? '');
    // Letters, spaces, hyphens and apostrophes only: no digits, dots, slashes or « @ », so no link can ride in the email.
    if (!preg_match("/^\\p{L}[\\p{L}\\p{M} '’-]*$/u", $v)) return null;
    if (preg_match_all('/./us', $v) > 60) return null;
    return $v;
}

function qp_clean_email($v): ?string
{
    if (!is_string($v)) return null;
    $v = trim($v);
    if ($v === '' || strlen($v) > 254 || preg_match('/[\r\n,;<>"]/', $v)) return null;
    return filter_var($v, FILTER_VALIDATE_EMAIL) !== false ? $v : null;
}

/** Keeps only known question IDs and option codes. */
function qp_clean_answers($v, array $data): ?array
{
    if (!is_array($v)) return null;
    $byId = [];
    foreach ($data['questions'] as $q) $byId[$q['id']] = $q;
    $out = [];
    foreach ($v as $id => $val) {
        if (!is_string($id) || !isset($byId[$id])) return null;
        $q = $byId[$id];
        $codes = array_map(function ($o) { return (string) $o['v']; }, $q['options']);
        $vals = is_array($val) ? array_values($val) : [$val];
        if (!$vals || count($vals) > count($codes) || ($q['type'] !== 'checkbox' && count($vals) !== 1)) return null;
        foreach ($vals as $x) {
            if (!is_string($x) && !is_int($x)) return null;
            if (!in_array((string) $x, $codes, true)) return null;
        }
        $out[$id] = array_values(array_unique(array_map('strval', $vals)));
    }
    return $out;
}

/** Piste IDs that exist, with why/notes keys that exist for that program. */
function qp_clean_pistes($v, array $data): ?array
{
    if (!is_array($v) || !$v || count($v) > 8) return null;
    $progs = [];
    foreach ($data['programs'] as $p) $progs[$p['id']] = $p;
    $out = [];
    $seen = [];
    foreach ($v as $item) {
        if (!is_array($item) || !isset($item['id']) || !is_string($item['id']) || !isset($progs[$item['id']]) || isset($seen[$item['id']])) return null;
        $seen[$item['id']] = true;
        $texts = $progs[$item['id']]['texts'] ?? [];
        $keys = [];
        foreach (['why', 'notes'] as $kind) {
            $list = $item[$kind] ?? [];
            if (!is_array($list) || count($list) > 8) return null;
            $keys[$kind] = [];
            foreach ($list as $k) {
                if (!is_string($k) || !isset($texts[$k])) return null;
                if (!in_array($k, $keys[$kind], true)) $keys[$kind][] = $k;
            }
        }
        $out[] = ['prog' => $progs[$item['id']], 'why' => $keys['why'], 'notes' => $keys['notes']];
    }
    return $out;
}

function qp_clean_tips($v, array $data): ?array
{
    if ($v === null) return [];
    if (!is_array($v) || count($v) > (int) $data['maxTips']) return null;
    $tips = [];
    foreach ($data['tips'] as $t) $tips[$t['id']] = $t;
    $out = [];
    foreach ($v as $id) {
        if (!is_string($id) || !isset($tips[$id])) return null;
        $out[$id] = $tips[$id];
    }
    return array_values($out);
}

/* ---------- Email ---------- */

function qp_tr($o, string $lang): string
{
    if (is_string($o)) return $o;
    if (is_array($o)) return (string) ($o[$lang] ?? $o['fr'] ?? '');
    return '';
}

function qp_h(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

/** The visitor's email: [subject, text, html]. */
function qp_build_email(array $data, string $lang, string $name, array $pistes, array $tips, array $answers): array
{
    $U = $data['ui'][$lang];
    $sep = $lang === 'fr' ? ' : ' : ': ';
    $gold = '#7F6128';
    $ink = '#1F1A1C';
    $ink2 = '#4D4549';

    // Answer summary, in the order of the questions.
    $answerLines = [];
    foreach ($data['questions'] as $q) {
        if (!isset($answers[$q['id']])) continue;
        $labels = [];
        foreach ($answers[$q['id']] as $code) {
            foreach ($q['options'] as $o) {
                if ((string) $o['v'] === $code) $labels[] = qp_tr($o, $lang);
            }
        }
        $answerLines[] = [qp_tr($q['short'], $lang), implode(', ', $labels)];
    }

    $hello = str_replace('{name}', $name, $U['emailHello']);
    $t = [];
    $t[] = $hello;
    $t[] = '';
    $t[] = $U['emailIntro'];
    $t[] = '';
    $t[] = strtoupper($U['resultsTitle']);
    $t[] = '';
    $p = [];
    $i = 0;
    foreach ($pistes as $x) {
        $i++;
        $prog = $x['prog'];
        $texts = $prog['texts'] ?? [];
        $why = trim(implode(' ', array_map(function ($k) use ($texts, $lang) { return qp_tr($texts[$k], $lang); }, $x['why'])));
        $notes = array_map(function ($k) use ($texts, $lang) { return qp_tr($texts[$k], $lang); }, $x['notes']);
        $conds = array_slice($prog['conditions'][$lang] ?? [], 0, 3);
        $link = qp_tr($prog['link'], $lang);
        $linkLabel = $prog['link'] == $data['generalLink'] ? $U['generalLink'] : $U['official'];

        $t[] = $i . '. ' . qp_tr($prog['name'], $lang);
        if ($why !== '') $t[] = $U['why'] . $sep . $why;
        $t[] = rtrim($U['conditions'] . $sep);
        foreach ($conds as $c) $t[] = '  - ' . $c;
        foreach ($notes as $n) $t[] = '  * ' . $n;
        $t[] = $linkLabel . $sep . $link;
        $t[] = '';

        $h = '<tr><td style="padding:0 0 22px">'
            . '<p style="margin:0 0 6px;font-family:Georgia,\'Times New Roman\',serif;font-size:19px;line-height:1.3;color:' . $ink . '">'
            . '<span style="display:inline-block;min-width:26px;color:' . $gold . ';font-weight:bold">' . $i . '.</span>' . qp_h(qp_tr($prog['name'], $lang)) . '</p>';
        if ($why !== '') $h .= '<p style="margin:0 0 8px;font-size:15px;line-height:1.55;color:' . $ink2 . '"><strong style="color:' . $ink . '">' . qp_h($U['why'] . $sep) . '</strong>' . qp_h($why) . '</p>';
        $h .= '<p style="margin:0 0 4px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:' . $gold . '">' . qp_h($U['conditions']) . '</p>'
            . '<ul style="margin:0 0 8px;padding-left:20px;font-size:14.5px;line-height:1.55;color:' . $ink2 . '">';
        foreach ($conds as $c) $h .= '<li style="margin:0 0 4px">' . qp_h($c) . '</li>';
        $h .= '</ul>';
        foreach ($notes as $n) $h .= '<p style="margin:0 0 6px;padding:8px 12px;border-left:3px solid #D9B979;background:#F4ECDD;font-size:14px;line-height:1.5;color:' . $ink2 . '">' . qp_h($n) . '</p>';
        $h .= '<p style="margin:6px 0 0;font-size:14.5px"><a href="' . qp_h($link) . '" style="color:' . $gold . ';text-decoration:underline">' . qp_h($linkLabel) . ' &rarr;</a></p>'
            . '</td></tr>';
        $p[] = $h;
    }

    $tipsText = [];
    $tipsHtml = '';
    if ($tips) {
        $t[] = strtoupper($U['tipsTitle']);
        $tipsHtml = '<h2 style="margin:8px 0 10px;font-family:Georgia,\'Times New Roman\',serif;font-weight:normal;font-size:21px;color:' . $ink . '">' . qp_h($U['tipsTitle']) . '</h2>'
            . '<ul style="margin:0 0 22px;padding-left:20px;font-size:15px;line-height:1.55;color:' . $ink2 . '">';
        foreach ($tips as $tip) {
            $t[] = '- ' . qp_tr($tip, $lang);
            $tipsHtml .= '<li style="margin:0 0 6px">' . qp_h(qp_tr($tip, $lang)) . '</li>';
        }
        $tipsHtml .= '</ul>';
        $t[] = '';
    }

    $answersHtml = '';
    if ($answerLines) {
        $t[] = strtoupper($U['emailAnswers']);
        $answersHtml = '<h2 style="margin:8px 0 10px;font-family:Georgia,\'Times New Roman\',serif;font-weight:normal;font-size:21px;color:' . $ink . '">' . qp_h($U['emailAnswers']) . '</h2>'
            . '<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;margin:0 0 22px;font-size:14px;line-height:1.5;color:' . $ink2 . '">';
        foreach ($answerLines as $l) {
            $t[] = '- ' . $l[0] . $sep . $l[1];
            $answersHtml .= '<tr><td style="padding:4px 12px 4px 0;vertical-align:top;color:' . $ink . ';font-weight:bold;width:40%">' . qp_h($l[0]) . '</td><td style="padding:4px 0;vertical-align:top">' . qp_h($l[1]) . '</td></tr>';
        }
        $answersHtml .= '</table>';
        $t[] = '';
    }

    $audit = $data['audit'][$lang];
    $cal = $data['calendly'];
    $t[] = strtoupper($U['nextTitle']);
    $t[] = $U['nextLead'];
    $t[] = '- ' . $U['auditTitle'] . $sep . $U['auditText'] . ' ' . $audit;
    $t[] = '- ' . $U['consultTitle'] . $sep . $U['consultText'] . ' ' . $cal;
    $t[] = '';
    $t[] = $U['disclaimer'];
    $t[] = $U['lawyer'];
    $t[] = '';
    $t[] = $U['emailSignature'];
    $t[] = QP_SITE;
    $t[] = '';
    $t[] = '--';
    $t[] = $U['emailFooter'];
    $text = implode("\n", $t) . "\n";

    $html = '<!doctype html><html lang="' . $lang . '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        . '<title>' . qp_h($U['emailSubject']) . '</title></head>'
        . '<body style="margin:0;padding:0;background:#FAF7F2;font-family:Arial,Helvetica,sans-serif;color:' . $ink . '">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FAF7F2"><tr><td align="center" style="padding:24px 12px">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:640px;background:#FFFFFF;border:1px solid #E6DED3;border-radius:12px;overflow:hidden">'
        . '<tr><td style="background:#1F1A1C;padding:20px 28px">'
        . '<p style="margin:0;font-family:Georgia,\'Times New Roman\',serif;font-size:22px;letter-spacing:.5px;color:#FFFFFF">Ottavi Law Firm</p>'
        . '<p style="margin:4px 0 0;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#D9B979">' . qp_h($lang === 'fr' ? 'Avocate en immigration canadienne' : 'Canadian immigration lawyer') . '</p>'
        . '</td></tr>'
        . '<tr><td style="padding:28px 28px 8px">'
        . '<p style="margin:0 0 12px;font-size:16px;line-height:1.55">' . qp_h($hello) . '</p>'
        . '<p style="margin:0 0 22px;font-size:15px;line-height:1.6;color:' . $ink2 . '">' . qp_h($U['emailIntro']) . '</p>'
        . '<h2 style="margin:0 0 14px;padding-bottom:8px;border-bottom:2px solid #D9B979;font-family:Georgia,\'Times New Roman\',serif;font-weight:normal;font-size:24px;color:' . $ink . '">' . qp_h($U['resultsTitle']) . '</h2>'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' . implode('', $p) . '</table>'
        . $tipsHtml . $answersHtml
        . '<div style="margin:0 0 22px;padding:16px 18px;border-radius:10px;background:#F3EEE6;font-size:13.5px;line-height:1.55;color:' . $ink2 . '">'
        . '<p style="margin:0 0 8px">' . qp_h($U['disclaimer']) . '</p><p style="margin:0">' . qp_h($U['lawyer']) . '</p></div>'
        . '<h2 style="margin:8px 0 8px;font-family:Georgia,\'Times New Roman\',serif;font-weight:normal;font-size:21px;color:' . $ink . '">' . qp_h($U['nextTitle']) . '</h2>'
        . '<p style="margin:0 0 12px;font-size:15px;line-height:1.55;color:' . $ink2 . '">' . qp_h($U['nextLead']) . '</p>'
        . '<p style="margin:0 0 4px;font-size:15px;font-weight:bold;color:' . $ink . '">' . qp_h($U['auditTitle']) . '</p>'
        . '<p style="margin:0 0 6px;font-size:14.5px;line-height:1.55;color:' . $ink2 . '">' . qp_h($U['auditText']) . '</p>'
        . '<p style="margin:0 0 16px;font-size:14.5px"><a href="' . qp_h($audit) . '" style="color:' . $gold . ';text-decoration:underline">' . qp_h($U['auditCta']) . ' &rarr;</a></p>'
        . '<p style="margin:0 0 4px;font-size:15px;font-weight:bold;color:' . $ink . '">' . qp_h($U['consultTitle']) . '</p>'
        . '<p style="margin:0 0 6px;font-size:14.5px;line-height:1.55;color:' . $ink2 . '">' . qp_h($U['consultText']) . '</p>'
        . '<p style="margin:0 0 24px;font-size:14.5px"><a href="' . qp_h($cal) . '" style="color:' . $gold . ';text-decoration:underline">' . qp_h($U['consultCta']) . ' &rarr;</a></p>'
        . '</td></tr>'
        . '<tr><td style="padding:16px 28px 22px;border-top:1px solid #E6DED3;font-size:12.5px;line-height:1.55;color:#6E6569">'
        . '<p style="margin:0 0 6px"><a href="' . QP_SITE . '/" style="color:#6E6569">ottavilawfirm.com</a></p>'
        . '<p style="margin:0">' . qp_h($U['emailFooter']) . '</p>'
        . '</td></tr></table></td></tr></table></body></html>';

    return [$U['emailSubject'], $text, $html];
}

/** Encodes a header value as RFC 2047 encoded words, split at character boundaries. */
function qp_mime_header(string $s): string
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

/* The one place that sends mail (swap in SMTP here later). `$to` and `$replyTo` are validated addresses. */
function qp_send_mail(string $to, string $subject, string $text, string $html, string $replyTo): bool
{
    $boundary = 'qp-' . bin2hex(random_bytes(12));
    $headers = [
        'From: ' . QP_FROM_NAME . ' <' . QP_FROM . '>',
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
    $subj = qp_mime_header($subject);

    if (qp_test_mode()) {
        static $n = 0;
        $n++;
        $dir = getenv('QP_TEST_DIR') ?: sys_get_temp_dir();
        $base = rtrim($dir, '/') . '/mail-' . date('His') . '-' . $n . ($to === QP_LAWYER ? '-copie' : '-visiteur');
        file_put_contents($base . '.eml', "To: $to\r\nSubject: $subj\r\n" . implode("\r\n", $headers) . "\r\n\r\n" . $body);
        file_put_contents($base . '.txt', "To: $to\nReply-To: $replyTo\nSubject: $subject\n\n" . $text);
        file_put_contents($base . '.html', $html);
        file_put_contents('php://stderr', "[qp test] mail to $to: $subject\n");
        return getenv('QP_TEST_MAIL_FAIL') !== '1';
    }
    return mail($to, $subj, $body, implode("\r\n", $headers), '-f' . QP_FROM);
}

/* ---------- systeme.io (newsletter sign-up, only with consent) ---------- */

function qp_http(string $method, string $url, string $key, ?array $json): array
{
    $headers = ['X-API-Key: ' . $key, 'Accept: application/json'];
    $payload = $json === null ? null : json_encode($json);
    if ($payload !== null) $headers[] = 'Content-Type: application/json';
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [CURLOPT_CUSTOMREQUEST => $method, CURLOPT_HTTPHEADER => $headers, CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => 8, CURLOPT_CONNECTTIMEOUT => 5]);
        if ($payload !== null) curl_setopt($ch, CURLOPT_POSTFIELDS, $payload);
        $res = curl_exec($ch);
        $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        return [$code, is_string($res) ? json_decode($res, true) : null];
    }
    $ctx = stream_context_create(['http' => ['method' => $method, 'header' => implode("\r\n", $headers), 'content' => (string) $payload,
        'timeout' => 8, 'ignore_errors' => true]]);
    $res = @file_get_contents($url, false, $ctx);
    $code = 0;
    foreach ($http_response_header ?? [] as $h) {
        if (preg_match('#^HTTP/\S+ (\d{3})#', $h, $m)) $code = (int) $m[1];
    }
    return [$code, is_string($res) ? json_decode($res, true) : null];
}

/** 'ok', 'failed' or 'disabled'. Creates the contact (or finds it if it exists) and adds the tool's tag. Logs nothing. */
function qp_systeme_subscribe(array $cfg, string $email, string $name, string $lang): string
{
    $key = (string) ($cfg['systeme_api_key'] ?? '');
    $tag = (int) ($cfg['systeme_tag_id'] ?? 0);
    if ($key === '' || $tag <= 0) return 'disabled';
    if (qp_test_mode()) {
        $dir = getenv('QP_TEST_DIR') ?: sys_get_temp_dir();
        file_put_contents(rtrim($dir, '/') . '/systeme.json', json_encode(['email' => $email, 'first_name' => $name, 'locale' => $lang, 'tagId' => $tag]));
        return getenv('QP_TEST_SYSTEME') === 'fail' ? 'failed' : 'ok';
    }
    try {
        $base = 'https://api.systeme.io/api';
        [$code, $body] = qp_http('POST', $base . '/contacts', $key,
            ['email' => $email, 'locale' => $lang, 'fields' => [['slug' => 'first_name', 'value' => $name]]]);
        $id = ($code >= 200 && $code < 300 && is_array($body) && isset($body['id'])) ? (int) $body['id'] : 0;
        if (!$id && in_array($code, [400, 409, 422], true)) {
            // Already a contact: look it up by email.
            [$code, $body] = qp_http('GET', $base . '/contacts?email=' . rawurlencode($email), $key, null);
            $items = is_array($body) ? ($body['items'] ?? $body['hydra:member'] ?? []) : [];
            foreach ((array) $items as $c) {
                if (is_array($c) && isset($c['id']) && strcasecmp((string) ($c['email'] ?? ''), $email) === 0) { $id = (int) $c['id']; break; }
            }
        }
        if (!$id) return 'failed';
        [$code] = qp_http('POST', $base . '/contacts/' . $id . '/tags', $key, ['tagId' => $tag]);
        // 422 here usually means the tag is already on the contact.
        return ($code >= 200 && $code < 300) || $code === 422 ? 'ok' : 'failed';
    } catch (Throwable $e) {
        return 'failed';
    }
}

/* ---------- Main ---------- */

function qp_main(): void
{
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
        header('Allow: POST');
        qp_fail('method', 405);
    }
    if (!qp_origin_ok()) qp_fail('origin', 403);
    $raw = file_get_contents('php://input', false, null, 0, 16384);
    $in = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($in)) qp_fail('json');

    $cfg = qp_config();
    $secret = qp_secret($cfg);
    $ip = qp_ip();
    $action = $in['action'] ?? '';

    if ($action === 'token') {
        if (!qp_rate('token|' . $ip, QP_TOKENS_PER_IP, $secret)) qp_fail('rate', 429);
        $t = time();
        qp_reply(['ok' => true, 't' => $t, 's' => hash_hmac('sha256', 'qp|' . $t, $secret)]);
    }
    if ($action !== 'send') qp_fail('json');

    // Honeypot: a field people never see. Bots that fill it get a quiet « ok » and nothing is sent.
    if (isset($in['website']) && $in['website'] !== '') qp_reply(['ok' => true]);

    $t = $in['t'] ?? null;
    $s = $in['s'] ?? null;
    if (!is_int($t) || !is_string($s) || !hash_equals(hash_hmac('sha256', 'qp|' . $t, $secret), $s)) qp_fail('token');
    $age = time() - $t;
    if ($age < QP_MIN_SECONDS) qp_fail('too_fast');
    if ($age > QP_MAX_SECONDS) qp_fail('expired');

    $lang = ($in['lang'] ?? '') === 'en' ? 'en' : 'fr';
    $name = qp_clean_name($in['name'] ?? null);
    if ($name === null) qp_fail('name');
    $email = qp_clean_email($in['email'] ?? null);
    if ($email === null) qp_fail('email');
    if (($in['consent_results'] ?? false) !== true) qp_fail('consent');
    $marketing = ($in['consent_marketing'] ?? false) === true;

    $data = include __DIR__ . '/programmes-data.php';
    if (!is_array($data)) qp_fail('server', 500);
    $pistes = qp_clean_pistes($in['pistes'] ?? null, $data);
    $tips = qp_clean_tips($in['tips'] ?? null, $data);
    $answers = qp_clean_answers($in['answers'] ?? [], $data);
    if ($pistes === null || $tips === null || $answers === null) qp_fail('invalid');

    if (!qp_rate('send|' . $ip, QP_SENDS_PER_IP, $secret)) qp_fail('rate', 429);
    if (!qp_rate('send|all', QP_SENDS_GLOBAL, $secret)) qp_fail('rate', 429);

    [$subject, $text, $html] = qp_build_email($data, $lang, $name, $pistes, $tips, $answers);
    if (!qp_send_mail($email, $subject, $text, $html, QP_LAWYER)) qp_fail('send', 502);

    // Newsletter sign-up only with the separate, unticked-by-default consent; its failure never blocks the results.
    $sio = $marketing ? qp_systeme_subscribe($cfg, $email, $name, $lang) : 'not_asked';
    $sioLabel = ['ok' => 'OK', 'failed' => 'échec (à ajouter à la main)', 'disabled' => 'désactivée (à ajouter à la main)', 'not_asked' => 'non demandée'][$sio];

    // Copy for Me Poughon, in French, with what she needs at the top. Reply-To is the visitor.
    $yes = $marketing ? 'OUI' : 'NON';
    $top = "Demande reçue par l'outil « Quel programme ? » sur ottavilawfirm.com\n\n"
        . "Prénom : $name\nCourriel : $email\nLangue : " . ($lang === 'fr' ? 'français' : 'anglais') . "\n"
        . "Accepte les courriels d'information (infolettre) : $yes\nInscription systeme.io : $sioLabel\n\n"
        . "Ces renseignements ne sont pas conservés sur le site. Copie du courriel envoyé :\n"
        . "------------------------------------------------------------\n\n";
    $topHtml = '<div style="max-width:640px;margin:0 auto 0;padding:16px 20px;background:#FFFFFF;border:2px solid #D9B979;border-radius:10px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1F1A1C">'
        . '<p style="margin:0 0 8px;font-weight:bold">Demande reçue par l\'outil « Quel programme ? » sur ottavilawfirm.com</p>'
        . '<p style="margin:0">Prénom : <strong>' . qp_h($name) . '</strong><br>Courriel : <strong>' . qp_h($email) . '</strong><br>'
        . 'Langue : ' . ($lang === 'fr' ? 'français' : 'anglais') . '<br>'
        . 'Accepte les courriels d\'information (infolettre) : <strong>' . $yes . '</strong><br>'
        . 'Inscription systeme.io : <strong>' . qp_h($sioLabel) . '</strong></p>'
        . '<p style="margin:8px 0 0;font-size:13px;color:#6E6569">Ces renseignements ne sont pas conservés sur le site. Copie du courriel envoyé ci-dessous.</p></div>';
    $copyHtml = preg_replace('/(<body[^>]*>)/', '$1<div style="padding:24px 12px 0">' . str_replace(['\\', '$'], ['\\\\', '\\$'], $topHtml) . '</div>', $html, 1);
    qp_send_mail(QP_LAWYER, '[Outil] ' . $subject . ' – ' . $name, $top . $text, (string) $copyHtml, $email);

    qp_reply(['ok' => true]);
}

try {
    qp_main();
} catch (Throwable $e) {
    qp_fail('server', 500);
}
