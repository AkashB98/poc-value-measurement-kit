"""POC value measurement kit — honest before/after measurement without a control group."""
from .plan import compute_plan_hash, verify_plan, diff_plans, make_plan
from .flags import novelty_decay_flag, volume_shift_flag, cherry_picked_flag
from .synthetic import make_planted_dataset, make_clean_dataset
from .readout import build_readout

__all__ = [
    "compute_plan_hash", "verify_plan", "diff_plans", "make_plan",
    "novelty_decay_flag", "volume_shift_flag", "cherry_picked_flag",
    "make_planted_dataset", "make_clean_dataset", "build_readout",
]
__version__ = "1.0.0"
