<?php
declare(strict_types=1);
namespace Usapd\ColdchainVialTracker;

final class ColdchainTracker
{
    public const BANDS = [
        'lyophilized_freezer' => ['min' => -25.0, 'max' => -15.0, 'base_days' => 365],
        'refrigerated_stock'  => ['min' => 2.0,   'max' => 8.0,   'base_days' => 30],
        'ambient_transit'     => ['min' => 15.0,  'max' => 25.0,  'base_days' => 7],
    ];
    public static function evaluate(string $band, array $readings): array
    {
        if (!isset(self::BANDS[$band])) throw new \InvalidArgumentException("Unknown storage band: {$band}");
        $cfg = self::BANDS[$band];
        $total = 0.0; $excHours = 0.0; $excCount = 0;
        foreach ($readings as $r) {
            $t = (float)$r['temp_c']; $h = max(0.0, (float)$r['hours']);
            $total += $h;
            if ($t < $cfg['min'] || $t > $cfg['max']) { $excHours += $h; $excCount++; }
        }
        $status = $excCount === 0 ? 'OK' : ($excHours <= 4.0 ? 'WATCH' : 'EXCURSION');
        $penalty = (int)round($excHours * ($band === 'refrigerated_stock' ? 2.0 : 5.0));
        return ['band' => $band, 'total_hours' => round($total, 2), 'excursion_hours' => round($excHours, 2), 'excursion_count' => $excCount, 'status' => $status, 'est_remaining_days' => max(0, $cfg['base_days'] - $penalty)];
    }
}
