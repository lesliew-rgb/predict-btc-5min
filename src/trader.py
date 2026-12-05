"""Trader: compare illustrative Scout probability with a sample market quote."""
from dataclasses import dataclass

@dataclass
class TraderResult:
    market_up_price: float
    fee_allowance: float
    net_up_price: float
    edge: float
    decision: str

def compare_market(up_probability: float, market_up_price: float,
                   fee_allowance: float = 0.02, min_edge: float = 0.05) -> TraderResult:
    if not 0 < market_up_price < 1:
        raise ValueError("market_up_price must be between 0 and 1")
    if not 0 <= fee_allowance < 1:
        raise ValueError("fee_allowance must be in [0, 1)")
    net_price = market_up_price + fee_allowance
    edge = up_probability - net_price
    decision = "PAPER_SIGNAL_UP" if edge >= min_edge else "PASS"
    return TraderResult(market_up_price, fee_allowance, net_price, edge, decision)
