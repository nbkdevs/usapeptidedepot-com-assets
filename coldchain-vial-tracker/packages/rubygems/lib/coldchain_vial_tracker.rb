# frozen_string_literal: true
module ColdchainVialTracker
  VERSION = "1.0.0"
  BANDS = {
    lyophilized_freezer: { min: -25.0, max: -15.0, base_days: 365 },
    refrigerated_stock:  { min: 2.0,   max: 8.0,   base_days: 30 },
    ambient_transit:     { min: 15.0,  max: 25.0,  base_days: 7 }
  }.freeze

  def self.evaluate(band, readings)
    key = band.to_sym
    cfg = BANDS[key] or raise ArgumentError, "Unknown storage band: #{band}"
    total = 0.0; exc_hours = 0.0; exc_count = 0
    readings.each do |r|
      t = r[:temp_c].to_f; h = [r[:hours].to_f, 0.0].max
      total += h
      if t < cfg[:min] || t > cfg[:max]
        exc_hours += h; exc_count += 1
      end
    end
    status = exc_count.zero? ? "OK" : (exc_hours <= 4.0 ? "WATCH" : "EXCURSION")
    penalty = (exc_hours * (key == :refrigerated_stock ? 2.0 : 5.0)).round
    { band: key.to_s, total_hours: total.round(2), excursion_hours: exc_hours.round(2), excursion_count: exc_count, status: status, est_remaining_days: [cfg[:base_days] - penalty, 0].max }
  end
end
