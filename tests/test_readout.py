import unittest
from poc_value.synthetic import make_planted_dataset
from poc_value.plan import make_plan
from poc_value.readout import build_readout, UNSUPPORTED

class TestReadout(unittest.TestCase):
    def test_contains_cannot_support(self):
        out = build_readout(make_planted_dataset(), make_plan())
        self.assertIn("Claims this readout cannot support:", out)
        self.assertIn("Causal lift", out)
        self.assertIn("Seasonality-adjusted effect", out)
    def test_no_ship_gate_language_as_decision(self):
        # The readout must state it is NOT a gate, not claim a ship decision.
        out = build_readout(make_planted_dataset(), make_plan())
        self.assertIn("it is not a gate", out)
    def test_unsupported_list_fixed(self):
        self.assertEqual(len(UNSUPPORTED), 5)

if __name__ == "__main__":
    unittest.main()
