# FX risk and forward hedging

[Back to overview](../README.md)

## Exposure and risk model

The group's FX work models **$850m** of USD-equivalent net exposure, comprising **EUR $400m, GBP $250m and JPY $200m**. The source uses historical observations, annualised currency volatilities, correlations and 10,000 simulated correlated FX paths.

The initial standalone FX findings report **95% VaR of $6.66m** and CVaR **$8.45m**. A separate forward-hedging analysis reports much larger **unhedged VaR of $80.1m**. These cannot be interpreted as the same baseline without reconciling exposure translation, volatility and P&L definitions.

## Proposed 40% forward hedge

| Metric | Unhedged | 40% forward hedge |
| --- | ---: | ---: |
| Simulated P&L standard deviation | $51.1m | $30.7m |
| 95% loss VaR | $80.1m | $42.9m |
| 95% expected shortfall | $98.4m | $53.9m |

The source reports a **46.4% VaR reduction** for the forward-hedging configuration.

## Interpretation

Currency forwards reduce sensitivity to exchange-rate movements but introduce forward-rate carry, basis, counterparty and liquidity considerations. “No upfront premium” is not equivalent to “economically costless.” Hedging percentages should reflect actual currency-specific cash flows and natural offsets.

## Evidence

Original archive: `Risks/René - Economic Demand & FX Risk/FX/`, with `delta_fx_risk.py`, historical FX tables, Monte Carlo risk outputs and forward-hedging findings. The source archive includes alternative prototype scripts; they should not be presented as one fully reconciled model.
