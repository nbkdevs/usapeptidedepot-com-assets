/// Analytical laboratory COA validation utilities.
/// For laboratory research use only. Not medical advice.
library coa_lot_verifier;

bool validateCas(String cas) {
  final parts = cas.trim().split('-');
  if (parts.length != 3) return false;
  final p1 = parts[0], p2 = parts[1], p3 = parts[2];
  if (p1.length < 2 || p1.length > 7 || p2.length != 2 || p3.length != 1) return false;
  final digits = '$p1$p2';
  if (!RegExp(r'^\d+$').hasMatch(digits) || !RegExp(r'^\d$').hasMatch(p3)) return false;
  final check = int.parse(p3);
  var sum = 0;
  for (var i = 0; i < digits.length; i++) {
    sum += (digits.length - i) * int.parse(digits[i]);
  }
  return sum % 10 == check;
}

String gradeHplcPurity(double purityPct) {
  if (purityPct < 0 || purityPct > 100) return 'Invalid Purity Value';
  if (purityPct >= 99.0) return 'Reference Grade (>=99%)';
  if (purityPct >= 98.0) return 'Analytical Grade (>=98%)';
  if (purityPct >= 95.0) return 'Standard Research Grade (>=95%)';
  return 'Below Standard Spec (<95%)';
}

Map<String, double> calcMsErrorPpm(double theoreticalDa, double observedDa) {
  if (theoreticalDa <= 0 || observedDa <= 0) throw ArgumentError('Molecular weights must be positive');
  final delta = double.parse((observedDa - theoreticalDa).toStringAsFixed(4));
  final ppm = double.parse((((observedDa - theoreticalDa) / theoreticalDa) * 1e6).toStringAsFixed(2));
  return {'deltaDa': delta, 'ppm': ppm};
}
