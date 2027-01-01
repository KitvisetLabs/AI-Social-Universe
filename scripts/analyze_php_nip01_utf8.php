<?php
// Original offline test only, not a WordPress plugin, relay, or auth component.
$base = __DIR__ . '/../research/architecture/';
$r15 = json_decode(file_get_contents($base.'canonical_utf8_fixture.json'), true, 512, JSON_THROW_ON_ERROR);
$r16 = json_decode(file_get_contents($base.'php_serialization_controls.json'), true, 512, JSON_THROW_ON_ERROR);
$cases = $r15['cases'];
$cases[] = $r16['extra_case'];
$actual=[];
foreach ($cases as $r) {
    $e=$r['event'];
    $array=[0,$e['pubkey'],$e['created_at'],$e['kind'],$e['tags'],$e['content']];
    $explicit=json_encode($array, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_LINE_TERMINATORS | JSON_THROW_ON_ERROR);
    $default=json_encode($array, JSON_THROW_ON_ERROR);
    $actual[$r['id']]=['hex'=>bin2hex($explicit),'sha256'=>hash('sha256',$explicit),'default_sha256'=>hash('sha256',$default)];
}
echo json_encode(['php'=>PHP_VERSION,'cases'=>$actual], JSON_THROW_ON_ERROR);
