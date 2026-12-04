import unittest
from poc_value.flags import novelty_decay_flag, volume_shift_flag, cherry_picked_flag
from poc_value.synthetic import make_planted_dataset, make_clean_dataset, CONTRACTED
from poc_value.plan import make_plan

class TestNovelty(unittest.TestCase):
    def test_fires_on_collapse(self):
        self.assertTrue(novelty_decay_flag([100,40,35,38], threshold=0.5)["fired"])
    def test_no_fire_on_sustained(self):
        self.assertFalse(novelty_decay_flag([100,95,98,102], threshold=0.5)["fired"])
    def test_ratio_value(self):
        r = novelty_decay_flag([100,50,50,50], threshold=0.5)
        self.assertEqual(r["ratio"], 0.5)
        self.assertFalse(r["fired"])  # ratio == threshold does not fire (< threshold)

class TestVolume(unittest.TestCase):
    def test_planted_fires_clean_does_not(self):
        plan = make_plan()
        for maker, expected in [(make_planted_dataset, True),(make_clean_dataset, False)]:
            ds = maker()
            r = volume_shift_flag(ds["baseline_records"], ds["poc_records"], plan["attributes"], plan["volume_shift_threshold"])
            self.assertEqual(r["fired"], expected, maker.__name__)

class TestCherry(unittest.TestCase):
    def test_partial_fires(self):
        r = cherry_picked_flag(CONTRACTED, CONTRACTED[:4], threshold=0.8)
        self.assertTrue(r["fired"]); self.assertEqual(r["coverage"], 0.4)
        self.assertEqual(len(r["missing_steps"]), 6)
    def test_full_no_fire(self):
        r = cherry_picked_flag(CONTRACTED, CONTRACTED, threshold=0.8)
        self.assertFalse(r["fired"]); self.assertEqual(r["coverage"], 1.0)

if __name__ == "__main__":
    unittest.main()
