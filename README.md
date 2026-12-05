# Predict BTC 5-Minute Market Analysis (Simulation Only)

A first runnable Python prototype for a BTC 5-minute prediction-market analysis workflow.

**Safety boundary:** this version is simulation-only. It does not connect to Predict.fun, does not place orders, and does not handle private keys or wallet credentials. Market and reference-price inputs are sample data until real, documented data adapters are added and tested.

## Modules
- `scout`: estimates an illustrative probability from a supplied BTC reference price and short-term change.
- `trader`: compares the estimated probability with a sample market price after a configurable fee allowance.
- `risk`: applies conservative paper-trading rules and position limits.
- `builder`: coordinates one analysis cycle and prints a report.

## Run
Requires Python 3.10+.

```bash
python main.py
```

No third-party packages are required.

## Important
The probability model in this prototype is a demonstration, not a validated forecasting model or investment advice. Do not use its output to place real trades. Before any live-data integration, verify the exact market resolution rules, oracle source, timestamps, fees, liquidity, and API documentation.
