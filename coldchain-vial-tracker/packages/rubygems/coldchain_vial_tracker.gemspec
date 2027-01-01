Gem::Specification.new do |s|
  s.name        = "coldchain_vial_tracker"
  s.version     = "1.0.0"
  s.summary     = "Laboratory cold-chain temperature excursion checker for -20C and 2-8C vial storage."
  s.description = "Evaluates laboratory freezer and refrigerator temperature logs for thermal excursions and estimates stability windows. For laboratory research use only."
  s.authors     = ["NBK Devs"]
  s.email       = ["nbkdevs@gmail.com"]
  s.files       = Dir["lib/**/*.rb", "README.md", "LICENSE"]
  s.homepage    = "https://www.usapeptidedepot.com/quality-standards"
  s.license     = "MIT"
  s.metadata    = {
    "homepage_uri"    => "https://www.usapeptidedepot.com/quality-standards",
    "source_code_uri" => "https://github.com/nbkdevs/coldchain-vial-tracker"
  }
  s.required_ruby_version = ">= 3.0"
end
