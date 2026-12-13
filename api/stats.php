<?php
/* Totaux anonymes de la mesure d'audience (api/visite.php). Lecture protégée par une clé : seule son empreinte est ici. */
declare(strict_types=1);
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

const EMPREINTE = 'a90234f3b03f6bb3b989d4d71c3c5707deee7219816d0895ffebca3dcf028ff1';
$cle = isset($_GET['cle']) && is_string($_GET['cle']) ? $_GET['cle'] : '';
if (!hash_equals(EMPREINTE, hash('sha256', $cle))) { http_response_code(404); exit; }

$jours = max(1, min(400, (int) ($_GET['jours'] ?? 7)));
$depuis = gmdate('Y-m-d', time() - ($jours - 1) * 86400);
$t = ['depuis' => $depuis, 'vues' => 0, 'visites' => 0, 'clics' => 0, 'par_jour' => [], 'pages' => [], 'sources' => [], 'fuseaux' => [], 'liens_cliques' => []];
$plus = function (array &$a, string $k): void { $a[$k] = ($a[$k] ?? 0) + 1; };
foreach (glob(__DIR__ . '/donnees/visites-*.log') ?: [] as $fichier) {
    if (substr(basename($fichier), 8, 7) < substr($depuis, 0, 7)) continue;
    $f = fopen($fichier, 'r');
    while ($f && ($brut = fgets($f)) !== false) {
        $l = explode("\t", rtrim($brut, "\n"));
        if (count($l) !== 7 || $l[0] < $depuis) continue;
        [$jour, $type, $page, $ref, $utm, $zone, $lien] = $l;
        if ($type === 'clic') { $t['clics']++; $plus($t['liens_cliques'], $lien); continue; }
        $t['vues']++;
        $plus($t['pages'], $page);
        $plus($t['par_jour'], $jour);
        if ($ref === 'interne') continue;          // page suivante d'une visite déjà comptée
        $t['visites']++;
        $plus($t['sources'], $utm !== '' ? $utm : ($ref !== '' ? $ref : 'direct'));
        $plus($t['fuseaux'], $zone !== '' ? $zone : 'inconnu');
    }
    if ($f) fclose($f);
}
foreach (['pages', 'sources', 'fuseaux', 'liens_cliques'] as $k) { arsort($t[$k]); $t[$k] = array_slice($t[$k], 0, 30, true); }
ksort($t['par_jour']);
echo json_encode($t, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
