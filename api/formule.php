<?php
/* "Cette formule m'intéresse" form of /accompagnement-emploi/.
 *
 * Emails the request to Me Poughon (Reply-To = the visitor) and sends the visitor a short confirmation. Stores NOTHING:
 * the only files written are anti-spam counters in the server's temp folder, deleted after 1 hour.
 * Same protections and JSON protocol as api/relecture.php. PHP 7.4+, no Composer.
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

const RV_PLANS = ['tremplin' => 'Tremplin (seul, 6 mois)', 'tribu' => 'Tribu (couple ou famille, 9 mois)', 'nsp' => 'Pas encore décidé'];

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
    $dir = rtrim(sys_get_temp_dir(), '/') . '/ottavi-fo-' . substr(hash('sha256', __DIR__), 0, 12);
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
    $plan = $in['plan'] ?? '';
    if (!is_string($plan) || !isset(RV_PLANS[$plan])) rv_fail('invalid');
    $phone = $in['phone'] ?? '';
    if (!is_string($phone) || !preg_match('/^[0-9 +().-]{0,30}$/', $phone)) rv_fail('phone');
    $phone = trim($phone);
    $message = rv_clean_message($in['message'] ?? '');
    if ($message === null) rv_fail('message');
    if (($in['consent'] ?? false) !== true) rv_fail('consent');

    if (!rv_rate('send|' . $ip, RV_SENDS_PER_IP, $secret)) rv_fail('rate', 429);
    if (!rv_rate('send|all', RV_SENDS_GLOBAL, $secret)) rv_fail('rate', 429);

    $lines = ['Prénom : ' . $name, 'Courriel : ' . $email, 'Téléphone : ' . ($phone !== '' ? $phone : 'non indiqué'), 'Formule : ' . RV_PLANS[$plan]];
    $text = "Nouvelle demande pour une formule d'accompagnement (ottavilawfirm.com)\n\n" . implode("\n", $lines)
        . ($message !== '' ? "\n\nMessage :\n" . $message : '')
        . "\n\nRépondez à ce courriel : la réponse part directement à la personne.\n";
    $para = function (string $t): string {
        return '<div style="max-width:560px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1F1A1C;white-space:pre-wrap">' . rv_h($t) . '</div>';
    };
    if (!rv_send_mail(RV_LAWYER, '[Formule] ' . $name . ' - ' . RV_PLANS[$plan], $text, $para($text), $email)) rv_fail('send', 502);

    // Short confirmation to the visitor (a failure here never blocks the request, the firm already has it).
    $ctext = "Bonjour $name,\n\nNous avons bien reçu votre demande au sujet de nos formules d'accompagnement. Nous vous recontactons rapidement.\n\nOttavi Law Firm\n" . RV_SITE . "\n";
    rv_send_mail($email, 'Nous avons bien reçu votre demande', $ctext, $para($ctext), RV_LAWYER);

    rv_reply(['ok' => true]);
}

try {
    rv_main();
} catch (Throwable $e) {
    rv_fail('server', 500);
}
