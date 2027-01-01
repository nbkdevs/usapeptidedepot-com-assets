import 'package:coa_lot_verifier/coa_lot_verifier.dart';
void main() {
  print('CAS 7732-18-5 valid: ' + validateCas('7732-18-5').toString());
  print('HPLC 99.4%: ' + gradeHplcPurity(99.4));
  print('MS error: ' + calcMsErrorPpm(1000.0, 1000.05).toString());
}
