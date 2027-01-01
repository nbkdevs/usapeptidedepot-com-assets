import 'package:test/test.dart';
import 'package:coa_lot_verifier/coa_lot_verifier.dart';
void main() {
  test('validateCas', () { expect(validateCas('7732-18-5'), isTrue); expect(validateCas('7732-18-6'), isFalse); });
  test('gradeHplcPurity', () { expect(gradeHplcPurity(99.5), 'Reference Grade (>=99%)'); });
  test('calcMsErrorPpm', () { final r = calcMsErrorPpm(1000.0, 1000.05); expect(r['ppm'], 50.0); });
}
