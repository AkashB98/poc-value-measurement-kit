#!/usr/bin/env python3
"""Golden evals — byte-stable across runs. No timestamps, no randomness in output.
Run: python evals/run_evals.py  (twice; output must be identical)
"""
import json, sys
sys.path.insert(0, ".")
from poc_value.plan import make_plan, verify_plan, diff_plans
from poc_value.synthetic import make_planted_dataset, make_clean_dataset
from poc_value.readout import evaluate, build_readout
import copy

def main():
    plan = make_plan()
    checks = []
    def check(name, passed):
        checks.append({"check": name, "passed": bool(passed)})
    check("plan_hash_verifies", verify_plan(plan)["match"])
    tampered = copy.deepcopy(plan); tampered["coverage_threshold"] = 0.2
    check("tampered_plan_fails_verification", not verify_plan(tampered, expected_hash=plan["plan_hash"])["match"])
    check("tamper_diff_names_field", any("coverage_threshold" in d for d in diff_plans(plan, tampered)))
    pf = evaluate(make_planted_dataset(), plan)
    check("planted_fires_exactly_3", sum(f["fired"] for f in pf) == 3)
    check("planted_novelty_fires", pf[0]["fired"])
    check("planted_volume_fires", pf[1]["fired"])
    check("planted_cherry_fires", pf[2]["fired"])
    cf = evaluate(make_clean_dataset(), plan)
    check("clean_fires_0", sum(f["fired"] for f in cf) == 0)
    out = build_readout(make_clean_dataset(), plan)
    check("readout_has_cannot_support_section", "Claims this readout cannot support:" in out)
    check("readout_names_causal_lift_limit", "Causal lift" in out)
    result = {"checks": checks, "passed": sum(c["passed"] for c in checks), "total": len(checks)}
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    return 0 if result["passed"] == result["total"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
