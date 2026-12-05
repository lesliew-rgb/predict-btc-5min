"""Scout: illustrative probability estimation from sample BTC inputs."""
from dataclasses import dataclass
import math

@dataclass
class ScoutResult:
    reference_price: float
    short_change_pct: float
    up_probability: float
    down_probability: float
    source_label: str

def estimate_probability(reference_price: float, short_change_pct: float,
                         source_label: str = "SAMPLE DATA") -> ScoutResult:
    """Return a bounded illustrative estimate; not a calibrated prediction model."""
    if reference_price <= 0:
        raise ValueError("reference_price must be positive")
    # A deliberately modest toy signal. Real calibration requires historical data.
    raw = 0.5 + max(-2.0, min(2.0, short_change_pct)) * 0.035
    up = max(0.05, min(0.95, raw))
    return ScoutResult(
        reference_price=reference_price,
        short_change_pct=short_change_pct,
        up_probability=up,
        down_probability=1.0 - up,
        source_label=source_label,
    )
