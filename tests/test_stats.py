import unittest
from poc_value.stats import psi_score, chi_square

class TestStats(unittest.TestCase):
    def test_psi_identical_zero(self):
        c = {"a": 50, "b": 50}
        self.assertEqual(psi_score(c, c), 0.0)
    def test_psi_skewed_large(self):
        self.assertGreater(psi_score({"a":100,"b":100,"c":100},{"a":90,"b":5,"c":5}), 0.25)
    def test_chi_identical_proportions(self):
        self.assertEqual(chi_square({"a":100,"b":100},{"a":50,"b":50}), 0.0)
    def test_chi_skewed_positive(self):
        self.assertGreater(chi_square({"a":100,"b":100},{"a":90,"b":10}), 0)

if __name__ == "__main__":
    unittest.main()
