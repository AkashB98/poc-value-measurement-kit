"""Three deterministic flags. No curve fitting, no causal methods."""
from .stats import psi_score, chi_square, counts_for


def novelty_decay_flag(weekly_usage, threshold=0.5):
    """Week-1 vs weeks-2+ ratio. Fires when sustained usage collapses."""
    if not weekly_usage or len(weekly_usage) < 2:
        return {"flag": "novelty_decay", "fired": False, "ratio": None,
                "week1": weekly_usage[0] if weekly_usage else None,
                "weeks2plus_mean": None, "threshold": threshold,
                "reason": "insufficient weeks"}
    week1 = float(weekly_usage[0])
    rest = [float(x) for x in weekly_usage[1:]]
    mean_rest = sum(rest) / len(rest)
    ratio = round(mean_rest / week1, 6) if week1 != 0 else 0.0
    fired = ratio < threshold
    return {"flag": "novelty_decay", "fired": fired, "ratio": ratio,
            "week1": week1, "weeks2plus_mean": round(mean_rest, 6),
            "threshold": threshold,
            "reason": f"ratio {ratio} < threshold {threshold}" if fired else f"ratio {ratio} >= threshold {threshold}"}


def volume_shift_flag(baseline_records, poc_records, attributes, threshold=0.25):
    """Per-attribute PSI + chi-square. Fires if any attribute PSI > threshold."""
    per = {}
    any_fired = False
    for attr in attributes:
        b = counts_for(baseline_records, attr)
        p = counts_for(poc_records, attr)
        psi = psi_score(b, p)
        chi = chi_square(b, p)
        fired = psi > threshold
        any_fired = any_fired or fired
        per[attr] = {"psi": psi, "chi_square": chi, "fired": fired,
                     "baseline_counts": b, "poc_counts": p}
    return {"flag": "volume_shift", "fired": any_fired, "threshold": threshold,
            "attributes": per,
            "reason": "at least one attribute shifted" if any_fired else "no attribute shifted beyond threshold"}


def cherry_picked_flag(contracted_steps, poc_steps, threshold=0.8):
    contracted = set(contracted_steps)
    poc = set(poc_steps)
    covered = sorted(contracted & poc)
    missing = sorted(contracted - poc)
    coverage = round(len(covered) / len(contracted), 6) if contracted else 1.0
    fired = coverage < threshold
    return {"flag": "cherry_picked_workflow", "fired": fired, "coverage": coverage,
            "threshold": threshold, "covered_steps": covered, "missing_steps": missing,
            "reason": f"coverage {coverage} < threshold {threshold}" if fired else f"coverage {coverage} >= threshold {threshold}"}
