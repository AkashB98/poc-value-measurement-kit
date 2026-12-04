"""Seeded synthetic datasets. Deterministic, no personal data.

Planted dataset: all three flags fire exactly.
Clean dataset: no flags fire.
Construction uses explicit counts (not sampling) so the outcome is
guaranteed, plus a seeded RNG for the weekly series metadata.
"""
import random

CONTRACTED = ["intake", "triage", "diagnosis", "draft_response", "review",
              "send", "follow_up", "escalate", "close", "survey"]


def _records(team_counts, ticket_counts, tenure_counts):
    # Build records by cycling each attribute list independently but deterministically.
    def expand(counts):
        out = []
        for k in sorted(counts):
            out.extend([k] * counts[k])
        return out
    teams = expand(team_counts)
    tickets = expand(ticket_counts)
    tenures = expand(tenure_counts)
    n = len(teams)
    # ticket/tenure lists have same total by construction in callers
    records = []
    for i in range(n):
        records.append({"team": teams[i], "ticket_type": tickets[i % len(tickets)],
                        "tenure_bucket": tenures[i % len(tenures)]})
    return records


def make_planted_dataset():
    rng = random.Random(42)
    baseline = _records(
        {"alpha": 100, "beta": 100, "gamma": 100},
        {"billing": 100, "bug": 100, "howto": 100},
        {"junior": 100, "mid": 100, "senior": 100},
    )
    poc = _records(
        {"alpha": 90, "beta": 5, "gamma": 5},
        {"billing": 90, "bug": 5, "howto": 5},
        {"junior": 5, "mid": 5, "senior": 90},
    )
    return {
        "name": "planted",
        "seed": 42,
        "weekly_usage": [100.0, 40.0, 35.0, 38.0],
        "before_metric": 62.0,
        "after_metric": 44.0,
        "baseline_records": baseline,
        "poc_records": poc,
        "contracted_steps": list(CONTRACTED),
        "poc_steps": ["intake", "triage", "draft_response", "send"],
        "rng_check": rng.randint(1, 1000000),  # deterministic: 654641 for seed 42 first call pattern may vary; not used in flags
    }


def make_clean_dataset():
    rng = random.Random(7)
    baseline = _records(
        {"alpha": 100, "beta": 100, "gamma": 100},
        {"billing": 100, "bug": 100, "howto": 100},
        {"junior": 100, "mid": 100, "senior": 100},
    )
    poc = _records(
        {"alpha": 34, "beta": 33, "gamma": 33},
        {"billing": 34, "bug": 33, "howto": 33},
        {"junior": 33, "mid": 34, "senior": 33},
    )
    return {
        "name": "clean",
        "seed": 7,
        "weekly_usage": [100.0, 95.0, 98.0, 102.0],
        "before_metric": 62.0,
        "after_metric": 58.0,
        "baseline_records": baseline,
        "poc_records": poc,
        "contracted_steps": list(CONTRACTED),
        "poc_steps": list(CONTRACTED),
        "rng_check": rng.randint(1, 1000000),
    }
