"""Hashed pre-registered success plan.

The plan is declared BEFORE the POC runs. Its sha256 is taken over
canonical JSON (sorted keys, compact separators). Any later edit to
any field changes the hash and produces a field-level diff.
No signing, keys, or version chain — by design (see README limits).
"""
import hashlib
import json


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def compute_plan_hash(plan_body):
    """plan_body: dict without the hash field itself."""
    body = {k: v for k, v in plan_body.items() if k != "plan_hash"}
    return hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest()


def make_plan(poc_name="support-copilot-poc",
              metrics=None,
              measurement_window=None,
              novelty_threshold=0.5,
              volume_shift_threshold=0.25,
              coverage_threshold=0.8,
              attributes=None):
    if metrics is None:
        metrics = [
            {"name": "median_resolution_minutes", "threshold": 45.0, "direction": "below"},
            {"name": "tickets_resolved_per_agent_week", "threshold": 22.0, "direction": "above"},
        ]
    if measurement_window is None:
        measurement_window = {"start": "2026-01-05", "end": "2026-02-01", "weeks": 4}
    if attributes is None:
        attributes = ["team", "ticket_type", "tenure_bucket"]
    body = {
        "poc_name": poc_name,
        "metrics": metrics,
        "measurement_window": measurement_window,
        "novelty_threshold": novelty_threshold,
        "volume_shift_threshold": volume_shift_threshold,
        "coverage_threshold": coverage_threshold,
        "attributes": attributes,
    }
    body["plan_hash"] = compute_plan_hash(body)
    return body


def diff_plans(original, current, prefix=""):
    """Return sorted list of field-level diff strings."""
    diffs = []
    orig = {k: v for k, v in original.items() if k != "plan_hash"}
    curr = {k: v for k, v in current.items() if k != "plan_hash"}
    keys = sorted(set(orig) | set(curr))
    for k in keys:
        path = f"{prefix}{k}" if not prefix else f"{prefix}.{k}"
        if k not in orig:
            diffs.append(f"{path}: <missing> -> {curr[k]!r}")
        elif k not in curr:
            diffs.append(f"{path}: {orig[k]!r} -> <missing>")
        elif isinstance(orig[k], dict) and isinstance(curr[k], dict):
            diffs.extend(diff_plans(orig[k], curr[k], prefix=path))
        elif orig[k] != curr[k]:
            diffs.append(f"{path}: {orig[k]!r} -> {curr[k]!r}")
    return sorted(diffs)


def verify_plan(plan_body, expected_hash=None):
    if expected_hash is None:
        expected_hash = plan_body.get("plan_hash", "")
    actual = compute_plan_hash(plan_body)
    return {"match": actual == expected_hash, "expected_hash": expected_hash, "actual_hash": actual}
