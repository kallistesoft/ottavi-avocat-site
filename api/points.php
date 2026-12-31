<?php
/* Estimated FSW selection grid (/100, pass mark 67) and CRS score, added to Me Poughon's copy only (never shown to the
 * visitor). Sources: canada.ca, Federal Skilled Worker selection factors and « critères du SCG » (CRS rules of
 * 2026-11-03). Based on the visitor's own statements; job-offer and high-wage points need a manual check. */
declare(strict_types=1);
if (!defined('QP_API')) { http_response_code(404); exit; }

/** @param array $a cleaned answers: question id => list of codes. @return string[] lines ([] when not applicable). */
function qp_points(array $a): array
{
    $v = function (string $k, $d = '') use ($a) { return $a[$k][0] ?? $d; };
    if ($v('ageExact') === '') return [];
    $age = (int) $v('ageExact');
    $spouse = $v('spouseComing') === 'yes';
    $col = $spouse ? 0 : 1; // [with spouse, without]
    $edu = $v('edu');
    if ($edu === 'bachelor' && $v('twoDegrees') === 'yes') $edu = 'two';
    $skilled = in_array($v('expType'), ['skilled', 'trade', 'unsure'], true);
    $can = $skilled ? (int) $v('expCan', '0') : 0;
    $for = $skilled ? (int) $v('expFor', '0') : 0;
    // Niveau déclaré → NCLC supposé : langue maternelle 10, avancé 7 (prudent), débutant sous 4.
    $nclc = ['4' => 10, '3' => 7, '1' => 0];
    $fr = $nclc[$v('fr')] ?? 0;
    $en = $nclc[$v('en')] ?? 0;
    $study = $v('studyCan', 'no');
    $ties = $a['ties'] ?? [];

    /* ----- Federal Skilled Worker grid ----- */
    $first = max($fr, $en);
    $second = min($fr, $en);
    $fLang = 4 * ($first >= 9 ? 6 : ($first === 8 ? 5 : ($first === 7 ? 4 : 0))) + ($second >= 5 ? 4 : 0);
    $fEdu = ['secondary' => 5, 'trade' => 15, 'college' => 19, 'bachelor' => 21, 'two' => 22, 'master' => 23, 'phd' => 25][$edu] ?? 0;
    $years = $can + $for;
    $fExp = $years >= 6 ? 15 : ($years >= 4 ? 13 : ($years >= 2 ? 11 : ($years === 1 ? 9 : 0)));
    $fAge = $age < 18 || $age >= 47 ? 0 : ($age <= 35 ? 12 : 47 - $age);
    $adapt = 0;
    if ($can >= 1) $adapt += 10;
    if ($study === '2' || $study === '3+') $adapt += 5;
    if ($spouse && $v('spouseStudy') === 'yes') $adapt += 5;
    if ($spouse && (int) $v('spouseExp', '0') >= 1) $adapt += 5;
    if ($spouse && (int) $v('spouseLang', '0') >= 4) $adapt += 5;
    if (array_intersect($ties, ['spouse', 'parent', 'child', 'sibling'])) $adapt += 5;
    $adapt = min(10, $adapt);
    $fsw = $fLang + $fEdu + $fExp + $fAge + $adapt;

    /* ----- Comprehensive Ranking System ----- */
    $ages = [18 => [90, 99], 19 => [95, 105], 30 => [95, 105], 31 => [90, 99], 32 => [85, 94], 33 => [80, 88], 34 => [75, 83],
        35 => [70, 77], 36 => [65, 72], 37 => [60, 66], 38 => [55, 61], 39 => [50, 55], 40 => [45, 50], 41 => [35, 39],
        42 => [25, 28], 43 => [15, 17], 44 => [5, 6]];
    $cAge = ($age >= 20 && $age <= 29) ? [100, 110][$col] : ($ages[$age][$col] ?? 0);
    $cEdu = ['secondary' => [28, 30], 'trade' => [84, 90], 'college' => [91, 98], 'bachelor' => [112, 120], 'two' => [119, 128],
        'master' => [126, 135], 'phd' => [140, 150]][$edu][$col] ?? 0;
    $p1 = function (int $n) use ($col) {
        if ($n >= 10) return [32, 34][$col];
        return [4 => [6, 6], 5 => [6, 6], 6 => [8, 9], 7 => [16, 17], 8 => [22, 23], 9 => [29, 31]][$n][$col] ?? 0;
    };
    $p2 = function (int $n) { return $n >= 9 ? 6 : ($n >= 7 ? 3 : ($n >= 5 ? 1 : 0)); };
    $cap2 = [22, 24][$col];
    $cLang = max(4 * $p1($fr) + min($cap2, 4 * $p2($en)), 4 * $p1($en) + min($cap2, 4 * $p2($fr)));
    $cWork = [[0, 35, 46, 56, 63, 70], [0, 40, 53, 64, 72, 80]][$col][min(5, $can)];
    $cSpouse = 0;
    if ($spouse) {
        $cSpouse = (['secondary' => 2, 'trade' => 6, 'college' => 7, 'bachelor' => 8, 'two' => 9, 'master' => 10, 'phd' => 10][$v('spouseEdu')] ?? 0)
            + 4 * (['5' => 1, '7' => 3, '9' => 5][$v('spouseLang')] ?? 0)
            + [0, 5, 7, 8, 9, 10][min(5, (int) $v('spouseExp', '0'))];
    }
    // Skill transferability. Language tier: all four skills at 9+ (2), 7+ (1).
    $tier = $first >= 9 ? 2 : ($first >= 7 ? 1 : 0);
    $eduTier = in_array($edu, ['two', 'master', 'phd'], true) ? 2 : (in_array($edu, ['trade', 'college', 'bachelor'], true) ? 1 : 0);
    $grid = function (int $row, int $level) { return $row && $level ? [1 => [1 => 13, 2 => 25], 2 => [1 => 25, 2 => 50]][$row][$level] : 0; };
    $canTier = min(2, $can);
    $forTier = $for >= 3 ? 2 : ($for >= 1 ? 1 : 0);
    $trEdu = min(50, $grid($eduTier, $tier) + $grid($eduTier, $canTier));
    $trFor = min(50, $grid($forTier, $tier) + $grid($forTier, $canTier));
    $trTrade = $v('tradeCert') === 'yes' ? ($first >= 7 ? 50 : ($first >= 5 ? 25 : 0)) : 0;
    $cTr = min(100, $trEdu + $trFor + $trTrade);
    $add = 0;
    if (in_array('sibling', $ties, true)) $add += 15;
    if ($fr >= 7) $add += $en >= 5 ? 50 : 25;
    if ($study === '1' || $study === '2') $add += 15;
    if ($study === '3+') $add += 30;
    if ($v('pnp') === 'yes') $add += 600;
    $add = min(600, $add);
    $crs = $cAge + $cEdu + $cLang + $cWork + $cSpouse + $cTr + $add;

    $lines = [
        'ESTIMATION (visible par vous seule, à partir des déclarations)',
        "Grille des travailleurs qualifiés : $fsw / 100 (seuil 67)",
        "  Langues $fLang · Études $fEdu · Expérience $fExp · Âge $fAge · Adaptabilité $adapt",
        "SCG estimé : $crs",
        "  Âge $cAge · Études $cEdu · Langues $cLang · Travail au Canada $cWork" . ($spouse ? " · Conjoint $cSpouse" : '') . " · Transférabilité $cTr · Points supplémentaires $add",
    ];
    if ($first < 7) $lines[] = 'Attention : sous NCLC 7, le minimum de langue des travailleurs qualifiés n\'est pas atteint.';
    if ($years === 0) $lines[] = 'Attention : moins d\'un an d\'expérience qualifiée, les travailleurs qualifiés exigent au moins un an.';
    if ($adapt < 10) $lines[] = 'À demander : grand-parent, oncle, tante, neveu ou nièce au Canada ? (adaptabilité +5)';
    if (!$skilled) $lines[] = 'Attention : emploi TEER 4 ou 5, expérience non comptée.';
    if ($v('expType') === 'unsure') $lines[] = 'À vérifier : la catégorie TEER de l\'emploi (expérience comptée comme qualifiée).';
    $lines[] = 'Langues estimées : langue maternelle = NCLC 10, avancé = NCLC 7, débutant = moins de 4. À confirmer par un test.';
    if ($v('offer') === 'yes') $lines[] = 'Offre d\'emploi : à vérifier. Grille : jusqu\'à 10 points d\'emploi réservé, non comptés. SCG : 50, 70 ou 100 si profession à salaire élevé (au lieu des points d\'expérience canadienne).';
    if ($can >= 1) $lines[] = 'SCG : ajouter 20, 40 ou 70 si l\'expérience canadienne est dans une profession à salaire élevé.';
    if ($v('tests') === 'no') $lines[] = 'Aucun test de langue pour l\'instant.';
    if (in_array($edu, ['trade', 'college'], true)) $lines[] = 'Diplôme à confirmer par l\'évaluation des diplômes (les points peuvent changer).';
    return $lines;
}
