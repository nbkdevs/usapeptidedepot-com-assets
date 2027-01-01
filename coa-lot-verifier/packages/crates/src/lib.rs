//! Analytical laboratory Certificate of Analysis (COA) verification utilities.
//! For laboratory research use only. Not medical advice.

/// Validates a CAS Registry Number (e.g., "7732-18-5") using its official modulo-10 check digit.
pub fn validate_cas(cas: &str) -> bool {
    let parts: Vec<&str> = cas.trim().split('-').collect();
    if parts.len() != 3 { return false; }
    let (p1, p2, p3) = (parts[0], parts[1], parts[2]);
    if p1.len() < 2 || p1.len() > 7 || p2.len() != 2 || p3.len() != 1 { return false; }
    let digits_str = format!("{}{}", p1, p2);
    if !digits_str.chars().all(|c| c.is_ascii_digit()) || !p3.chars().all(|c| c.is_ascii_digit()) { return false; }
    let check: u32 = p3.parse().unwrap_or(10);
    let sum: u32 = digits_str.chars().rev().enumerate().map(|(i, c)| (i as u32 + 1) * c.to_digit(10).unwrap_or(0)).sum();
    sum % 10 == check
}

/// Grades an HPLC purity percentage into standard laboratory tiers.
pub fn grade_hplc_purity(purity_pct: f64) -> &'static str {
    if !(0.0..=100.0).contains(&purity_pct) { "Invalid Purity Value" }
    else if purity_pct >= 99.0 { "Reference Grade (>=99%)" }
    else if purity_pct >= 98.0 { "Analytical Grade (>=98%)" }
    else if purity_pct >= 95.0 { "Standard Research Grade (>=95%)" }
    else { "Below Standard Spec (<95%)" }
}

/// Calculates Mass Spectrometry observed vs. theoretical error in (delta_da, ppm).
pub fn calc_ms_error_ppm(theoretical_da: f64, observed_da: f64) -> Result<(f64, f64), &'static str> {
    if theoretical_da <= 0.0 || observed_da <= 0.0 { return Err("Molecular weights must be positive"); }
    let delta = ((observed_da - theoretical_da) * 10000.0).round() / 10000.0;
    let ppm = (((observed_da - theoretical_da) / theoretical_da) * 1_000_000.0 * 100.0).round() / 100.0;
    Ok((delta, ppm))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn test_validate_cas() { assert!(validate_cas("7732-18-5")); assert!(validate_cas("50-00-0")); assert!(!validate_cas("7732-18-6")); }
    #[test] fn test_grade_hplc() { assert_eq!(grade_hplc_purity(99.3), "Reference Grade (>=99%)"); assert_eq!(grade_hplc_purity(98.5), "Analytical Grade (>=98%)"); }
    #[test] fn test_ms_ppm() { let (d, p) = calc_ms_error_ppm(1000.0, 1000.05).unwrap(); assert_eq!(d, 0.05); assert_eq!(p, 50.0); }
}
