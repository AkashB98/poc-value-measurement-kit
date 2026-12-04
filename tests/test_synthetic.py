import unittest
from poc_value.synthetic import make_planted_dataset, make_clean_dataset
from poc_value.readout import evaluate
from poc_value.plan import make_plan

class TestSynthetic(unittest.TestCase):
    def test_deterministic(self):
        a = make_planted_dataset(); b = make_planted_dataset()
        self.assertEqual(a["weekly_usage"], b["weekly_usage"])
        self.assertEqual(a["poc_records"], b["poc_records"])
    def test_planted_fires_exactly_three(self):
        flags = evaluate(make_planted_dataset(), make_plan())
        self.assertEqual([f["fired"] for f in flags], [True, True, True])
    def test_clean_fires_none(self):
        flags = evaluate(make_clean_dataset(), make_plan())
        self.assertEqual([f["fired"] for f in flags], [False, False, False])

if __name__ == "__main__":
    unittest.main()
