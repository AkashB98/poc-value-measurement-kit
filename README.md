# poc-value-measurement-kit

Measure a no-control-group, before/after AI proof-of-concept (POC) **honestly** — without pretending a before/after delta is causal lift.

Most POC readouts fail in quiet, predictable ways: the success bar gets moved after the results are in, week-1 novelty usage is reported as sustained adoption, the POC quietly runs on an unrepresentative slice of users, and only the easy steps of a workflow are ever tested. This kit makes each of those failures a deterministic, checkable flag — and prints, in every readout, the claims the readout **cannot** support.

> Stdlib-only Python. No dependencies, no API keys, no personal data. Deterministic synthetic data.

## What it proves about the author

- **Measurement discipline for Applied AI / FDE work:** pre-registration, distribution-shift checks, and coverage checks applied to AI POCs — the work that separates a demo from evidence a customer can trust.
- **Honest-by-design engineering:** the tool refuses whole classes of overclaim (no causal estimate, no synthetic control, no ship/no-ship gate) instead of adding them as features.
- **Shipped-product quality:** working code, 22 real unit tests, a byte-stable golden eval, and a demo that runs end-to-end in seconds.

## The four pieces

### 1. Hashed pre-registered success plan
Metrics, thresholds, and the measurement window are declared **before** the POC. The plan's SHA-256 is taken over canonical JSON (sorted keys, compact separators).

- Any later edit → hash mismatch.
- `diff_plans()` shows the exact field-level change, e.g. `novelty_threshold: 0.5 -> 0.1`.
- No signing, keys, or version chain — deliberately out of scope (see Limits).

### 2. Novelty decay flag
Week-1 usage vs. the mean of weeks 2+:

```
ratio = mean(weeks 2+) / week 1
fires when ratio < threshold (default 0.5)
```

No curve fitting. A POC that spikes on launch week and collapses is flagged, not smoothed.

### 3. Volume shift flag
Compares the distribution of 2–3 declared attributes — `team`, `ticket_type`, `tenure_bucket` — between POC users and the baseline population, using a stdlib PSI-style score plus a chi-square statistic per attribute. Fires when any attribute's PSI exceeds the threshold (default 0.25).

No propensity matching, no synthetic control, no difference-in-differences — by design.

### 4. Cherry-picked workflow flag
Set coverage of POC sub-steps against the contracted workflow steps:

```
coverage = |POC steps ∩ contracted steps| / |contracted steps|
fires when coverage < threshold (default 0.8)
```

Missing steps are named explicitly.

### Readout
A fixed-format readout: plan verification, the descriptive before/after change, each flag with its reason, and a mandatory section:

**Claims this readout cannot support** — causal lift, seasonality-adjusted effect, counterfactual outcome, generalisation beyond the POC population, and a ship / no-ship decision. There is no gate and no rollout state machine; a human decides.

## Quick start

```bash
python demo.py            # or: python -m poc_value
python -m unittest discover -s tests -v
python evals/run_evals.py
```

No install step. Python 3.10+.

## Results on the seeded synthetic data

Pre-registered plan hash: `47812af843f83da12b7a8f6118b7190963968df598e544ff660e3a38341a8cab`

| Dataset | Before → After | Novelty | Volume shift | Cherry-picked | Flags fired |
|---|---|---|---|---|---|
| Planted (flags built in) | 62.0 → 44.0 (Δ 18.0, descriptive only) | **fired** — ratio 0.377 < 0.5 | **fired** | **fired** — coverage 0.4 < 0.8 | **3 / 3** |
| Clean control | 62.0 → 58.0 (Δ 4.0, descriptive only) | no — ratio 0.983 | no | no — coverage 1.0 | **0 / 3** |

The planted dataset fires **exactly** the three planted flags; the clean control fires none. The golden eval asserts both, plus hash verification, tamper detection, and the cannot-support section: **10/10 checks, byte-stable across runs**.

## Honest limits

- **Not causal.** Without a control group, no before/after tool can estimate lift. This kit flags threats to a naive reading; it does not fix them.
- **PSI / chi-square are descriptive shift scores** at the declared thresholds — not a substitute for a designed experiment or a matched comparison.
- **The plan hash detects edits; it does not authenticate who made them.** No signatures, keys, timestamps from a trusted authority, or version chain.
- **Novelty is a two-bucket ratio** (week 1 vs. weeks 2+), not a decay model.
- Synthetic data is illustrative. Plug in your own POC exports with the same record shape (`team`, `ticket_type`, `tenure_bucket`) to run it on a real POC.

## Layout

```
poc_value/   plan.py (hash + diff) · flags.py · stats.py (PSI, chi-square)
             synthetic.py (planted + clean) · readout.py · demo.py
tests/       22 unittest tests
evals/       run_evals.py + golden.json (byte-stable)
demo.py      end-to-end demo, exit 0
```

## License

MIT — see `LICENSE`.

*Built with AI assistance; all design cuts (what the kit deliberately does not do) and verification are the author's.*
