"""Builder: runs one end-to-end simulation cycle."""
from .scout import estimate_probability
from .trader import compare_market
from .risk import evaluate

def run_demo():
    # Explicitly fictional/sample inputs; replace only after documented adapters exist.
    sample_reference_price = 68000.0
    sample_short_change_pct = 0.35
    sample_market_up_price = 0.48
    fee_allowance = 0.02

    scout = estimate_probability(
        sample_reference_price, sample_short_change_pct, "SAMPLE / NOT LIVE"
    )
    trader = compare_market(
        scout.up_probability, sample_market_up_price, fee_allowance
    )
    risk = evaluate(trader.edge)

    print("\n=== Predict BTC 5-Minute | SIMULATION ONLY ===")
    print(f"Reference BTC price : ${scout.reference_price:,.2f} ({scout.source_label})")
    print(f"Short change        : {scout.short_change_pct:+.3f}%")
    print(f"Scout UP estimate   : {scout.up_probability:.1%}")
    print(f"Scout DOWN estimate : {scout.down_probability:.1%}")
    print(f"Sample market UP    : {trader.market_up_price:.1%}")
    print(f"Fee allowance       : {trader.fee_allowance:.1%}")
    print(f"Estimated edge      : {trader.edge:+.1%}")
    print(f"Trader decision     : {trader.decision}")
    print(f"Risk allowed        : {risk.allowed}")
    print(f"Paper units         : {risk.paper_units}")
    print(f"Risk note           : {risk.reason}")
    print("\nNo live data fetched. No wallet connected. No order placed.\n")
