"""Stdlib-only distribution comparison: PSI-style score and chi-square."""
import math
from collections import Counter


def distribution(counts):
    total = sum(counts.values())
    if total == 0:
        return {}
    return {k: v / total for k, v in sorted(counts.items())}


def psi_score(baseline_counts, poc_counts, eps=1e-6):
    keys = sorted(set(baseline_counts) | set(poc_counts))
    base = distribution(baseline_counts)
    poc = distribution(poc_counts)
    total = 0.0
    for k in keys:
        b = max(base.get(k, 0.0), eps)
        p = max(poc.get(k, 0.0), eps)
        total += (p - b) * math.log(p / b)
    return round(total, 6)


def chi_square(baseline_counts, poc_counts):
    """Chi-square statistic comparing poc counts to baseline proportions."""
    keys = sorted(set(baseline_counts) | set(poc_counts))
    base = distribution(baseline_counts)
    poc_total = sum(poc_counts.values())
    if poc_total == 0:
        return 0.0
    stat = 0.0
    for k in keys:
        expected = base.get(k, 0.0) * poc_total
        if expected == 0:
            continue
        observed = poc_counts.get(k, 0)
        stat += (observed - expected) ** 2 / expected
    return round(stat, 6)


def counts_for(records, attribute):
    return dict(sorted(Counter(r[attribute] for r in records).items()))
