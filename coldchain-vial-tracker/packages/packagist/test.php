<?php
require __DIR__ . '/src/ColdchainTracker.php';
use Usapd\ColdchainVialTracker\ColdchainTracker;
$res = ColdchainTracker::evaluate('refrigerated_stock', [['temp_c' => 4.2, 'hours' => 12], ['temp_c' => 10.5, 'hours' => 2]]);
if ($res['status'] !== 'WATCH' || $res['excursion_count'] !== 1) { fwrite(STDERR, "Test failed\n"); exit(1); }
echo "PHP Packagist test passed\n";
