<?php
/* Mesure d'audience maison, sans témoins : une ligne par page vue ou clic sortant (assets/site.js).
 * Aucune adresse IP, aucun identifiant et aucun agent utilisateur ne sont enregistrés. */
declare(strict_types=1);
ini_set('display_errors', '0');
header('Cache-Control: no-store');
http_response_code(204);

const DOSSIER = __DIR__ . '/donnees';
if ($_SERVER['REQUEST_METHOD'] !== 'POST') exit;
if (preg_match('/bot|crawl|spider|headless|preview/i', $_SERVER['HTTP_USER_AGENT'] ?? '')) exit;
$d = json_decode((string) file_get_contents('php://input', false, null, 0, 2000), true);
if (!is_array($d)) exit;

function champ(array $d, string $k, string $permis, int $max): string {
    $v = isset($d[$k]) && is_string($d[$k]) ? $d[$k] : '';
    return substr(preg_replace('#[^' . $permis . ']#', '', $v), 0, $max);
}
$type = ($d['t'] ?? '') === 'clic' ? 'clic' : 'vue';
$page = champ($d, 'p', 'a-zA-Z0-9/_.\-', 120);
if ($page === '' || $page[0] !== '/') exit;

if (!is_dir(DOSSIER) && !mkdir(DOSSIER, 0700)) exit;
if (!is_file(DOSSIER . '/.htaccess')) file_put_contents(DOSSIER . '/.htaccess', "Require all denied\n");
$fichier = DOSSIER . '/visites-' . gmdate('Y-m') . '.log';
if (is_file($fichier) && filesize($fichier) > 8 * 1024 * 1024) exit;   // borne contre les abus
$ligne = [gmdate('Y-m-d'), $type, $page,
    champ($d, 'r', 'a-zA-Z0-9.\-', 80), champ($d, 's', 'a-zA-Z0-9_\-', 40),
    champ($d, 'z', 'a-zA-Z_/+\-0-9', 40), champ($d, 'c', 'a-zA-Z0-9/_.:\-', 160)];
file_put_contents($fichier, implode("\t", $ligne) . "\n", FILE_APPEND | LOCK_EX);
