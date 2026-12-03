<?php
// Příznak „hledat potomky“ u osob rodokmenu (rodokmen.peterka.cloud/api/potomci).
//   GET  → {"<slug>": {"od": "2026-12-03 10:15", "pozn": "…"}, …}
//   POST {"slug": "…", "on": true|false, "pozn": "…"} s hlavičkou X-Rodokmen: 1 → označí / zruší, vrátí celý seznam
// Přístup hlídá nginx (cookie s otiskem hesla, viz nuc-nginx.conf). Data: ../stav/potomci.json (mimo public);
// nasadit_nuc.sh si je před sestavením webu stáhne do data/potomci.json. Na NUC ho nahrává nasadit_nuc.sh.
declare(strict_types=1);

date_default_timezone_set('Europe/Prague');

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

$file = __DIR__ . '/../stav/potomci.json';
$osoby = __DIR__ . '/../public/osoba/';

function vystup(array $d): void
{
	echo json_encode((object) $d, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
}

function chyba(int $kod, string $text): void
{
	http_response_code($kod);
	echo json_encode(['chyba' => $text], JSON_UNESCAPED_UNICODE);
	exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
	$d = is_file($file) ? json_decode((string) file_get_contents($file), true) : [];
	vystup(is_array($d) ? $d : []);
	exit;
}
// vlastní hlavička: formulář z cizí stránky ji poslat nemůže
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || ($_SERVER['HTTP_X_RODOKMEN'] ?? '') !== '1') {
	chyba(400, 'Špatný požadavek.');
}
$in = json_decode((string) file_get_contents('php://input', false, null, 0, 4096), true);
$slug = is_array($in) ? (string) ($in['slug'] ?? '') : '';
if (!preg_match('/^[a-z0-9-]{1,100}$/', $slug) || !is_dir($osoby . $slug)) {
	chyba(400, 'Neznámá osoba.');
}
$pozn = trim(preg_replace('/\s+/u', ' ', strip_tags((string) ($in['pozn'] ?? ''))) ?? '');
$pozn = mb_substr($pozn, 0, 300);

$fh = fopen($file, 'c+');
if ($fh === false || !flock($fh, LOCK_EX)) {
	chyba(500, 'Nejde uložit.');
}
$d = json_decode((string) stream_get_contents($fh), true);
$d = is_array($d) ? $d : [];
if (!empty($in['on'])) {
	$d[$slug] = ['od' => date('Y-m-d H:i'), 'pozn' => $pozn];
} else {
	unset($d[$slug]);
}
ftruncate($fh, 0);
rewind($fh);
fwrite($fh, json_encode((object) $d, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT) . "\n");
fflush($fh);
flock($fh, LOCK_UN);
fclose($fh);
vystup($d);
