from .plan import make_plan, verify_plan, compute_plan_hash, diff_plans
from .synthetic import make_planted_dataset, make_clean_dataset
from .readout import build_readout, evaluate


def main():
    plan = make_plan()
    print(f"Pre-registered plan hash: {plan['plan_hash']}")
    print(f"Plan verified: {verify_plan(plan)['match']}")
    tampered = dict(plan)
    tampered = {**plan, "novelty_threshold": 0.1}
    print(f"Tampered plan verified: {verify_plan(tampered, expected_hash=plan['plan_hash'])['match']}")
    print(f"Tamper diff: {diff_plans(plan, tampered)}")
    print()
    for maker in (make_planted_dataset, make_clean_dataset):
        ds = maker()
        print(build_readout(ds, plan), end="")
        flags = evaluate(ds, plan)
        print(f"[{ds['name']}] flags fired: {sum(1 for f in flags if f['fired'])}/3")
        print()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
