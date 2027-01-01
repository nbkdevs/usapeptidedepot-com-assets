import unittest
from lab_molarity_calc import calc_molarity, calc_dilution, analyze_sequence
class TestCore(unittest.TestCase):
    def test_molarity(self):
        r = calc_molarity(10, 2, 1000)
        self.assertEqual(r["concentration"]["mg_per_ml"], 5.0)
        self.assertEqual(r["mm"], 5.0)
    def test_dilution(self):
        r = calc_dilution(10, 2, 500)
        self.assertEqual(r["stock_volume"], 100.0)
    def test_sequence(self):
        r = analyze_sequence("GHK")
        self.assertEqual(r["length"], 3)
if __name__ == "__main__":
    unittest.main()
