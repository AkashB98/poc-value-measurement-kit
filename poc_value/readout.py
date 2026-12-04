"""Fixed-format readout. Always includes what it cannot support."""
from .plan import verify_plan
from .flags import novelty_decay_flag, volume_shift_flag, cherry_picked_flag

UNSUPPORTED = [
    "Causal lift — there is no control group, so this readout cannot attribute the change to the POC.",
    "Seasonality-adjusted effect — no seasonal model was fitted and none is claimed.",
    "Counterfactual outcome — what would have happened without the POC is not estimated.",
    "Generalisation beyond the POC population — POC users may differ from the wider population (see volume-shift flag).",
    "A ship / no-ship decision — this readout informs a human decision; it is not a gate.",
]


def evaluate(dataset, plan):
    novelty = novelty_decay_flag(dataset["weekly_usage"], threshold=plan["novelty_threshold"])
    volume = volume_shift_flag(dataset["baseline_records"], dataset["poc_records"],
                               attributes=plan["attributes"], threshold=plan["volume_shift_threshold"])
    cherry = cherry_picked_flag(dataset["contracted_steps"], dataset["poc_steps"],
                                threshold=plan["coverage_threshold"])
    return [novelty, volume, cherry]


def build_readout(dataset, plan):
    flags = evaluate(dataset, plan)
    verification = verify_plan(plan)
    delta = round(dataset["before_metric"] - dataset["after_metric"], 6)
    lines = []
    lines.append(f"POC Readout: {plan['poc_name']} (dataset: {dataset['name']})")
    lines.append(f"Plan hash verified: {verification['match']} ({verification['actual_hash']})")
    lines.append(f"Measurement window: {plan['measurement_window']['start']} to {plan['measurement_window']['end']} ({plan['measurement_window']['weeks']} weeks)")
    lines.append(f"Before metric: {dataset['before_metric']}")
    lines.append(f"After metric: {dataset['after_metric']}")
    lines.append(f"Observed before/after change: {delta} (descriptive only, not causal)")
    lines.append("Flags:")
    for f in flags:
        lines.append(f"- {f['flag']}: fired={f['fired']} — {f['reason']}")
    fired = [f["flag"] for f in flags if f["fired"]]
    lines.append(f"Flags fired: {len(fired)} ({', '.join(fired) if fired else 'none'})")
    lines.append("")
    lines.append("Claims this readout cannot support:")
    for item in UNSUPPORTED:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"
