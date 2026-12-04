import unittest, copy
from poc_value.plan import make_plan, compute_plan_hash, verify_plan, diff_plans

class TestPlan(unittest.TestCase):
    def test_hash_stable(self):
        p = make_plan()
        self.assertEqual(p["plan_hash"], compute_plan_hash(p))
        self.assertEqual(len(p["plan_hash"]), 64)
    def test_verify_ok(self):
        p = make_plan()
        self.assertTrue(verify_plan(p)["match"])
    def test_tamper_detected(self):
        p = make_plan()
        t = copy.deepcopy(p); t["novelty_threshold"] = 0.1
        self.assertFalse(verify_plan(t, expected_hash=p["plan_hash"])["match"])
    def test_diff_names_field(self):
        p = make_plan()
        t = copy.deepcopy(p); t["novelty_threshold"] = 0.1
        d = diff_plans(p, t)
        self.assertTrue(any("novelty_threshold" in x for x in d))
    def test_diff_empty_when_same(self):
        p = make_plan()
        self.assertEqual(diff_plans(p, copy.deepcopy(p)), [])
    def test_canonical_order_independent(self):
        a = {"b": 1, "a": 2}; b = {"a": 2, "b": 1}
        self.assertEqual(compute_plan_hash(a), compute_plan_hash(b))

if __name__ == "__main__":
    unittest.main()
