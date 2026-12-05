"""Risk: conservative paper-only position sizing."""
from dataclasses import dataclass

@dataclass
class RiskResult:
    allowed: bool
    paper_units: float
    reason: str

def evaluate(edge: float, bankroll_units: float = 100.0,
             max_risk_fraction: float = 0.01, min_edge: float = 0.05) -> RiskResult:
    if bankroll_units <= 0:
        return RiskResult(False, 0.0, "Invalid paper bankroll")
    if edge < min_edge:
        return RiskResult(False, 0.0, "No sufficiently clear edge; pass")
    # Fixed small paper allocation, capped at 1% of paper bankroll.
    units = min(1.0, bankroll_units * max_risk_fraction)
    return RiskResult(True, round(units, 4), "Paper-only allocation; no order is sent")
