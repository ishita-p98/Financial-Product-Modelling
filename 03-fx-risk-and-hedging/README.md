# FX risk and forward hedging

[Back to overview](../README.md)

## Exposure and risk model

The group's FX work models **$850m** of USD-equivalent net exposure, comprising **EUR $500m, GBP $250m and JPY $100m in the executable FX script** (some descriptive materials instead report EUR $400m / GBP $250m / JPY $200m). The executable source generates synthetic historical FX observations, calculates currency volatilities and correlations, and simulates 10,000 FX paths. **The simulation does not actually impose the estimated cross-currency correlation matrix on the projected paths**; it simulates each currency independently. Its volatility time scaling also requires correction before treating the output as a calibrated annual VaR.

The initial standalone FX findings report **95% VaR of $6.66m** and CVaR **$8.45m**. A separate forward-hedging analysis reports much larger **unhedged VaR of $80.1m**. These cannot be interpreted as the same baseline without reconciling exposure translation, volatility and P&L definitions.


![Historical FX movements](figures/fx_trend_analysis_graph_20251124_193114.png)

*Original group analysis: historical movements in currencies relevant to Delta's modelled exposures.*

![Simulated FX loss distribution](figures/fx_loss_distribution_mc_20251124_193114.png)

*Original group Monte Carlo output: currency loss distribution for the standalone FX configuration.*

## Proposed 40% forward hedge

| Metric | Unhedged | 40% forward hedge |
| --- | ---: | ---: |
| Simulated P&L standard deviation | $51.1m | $30.7m |
| 95% loss VaR | $80.1m | $42.9m |
| 95% expected shortfall | $98.4m | $53.9m |

The source reports a **46.4% VaR reduction** for the forward-hedging configuration.


![FX hedging illustration](figures/fx_hedge.jpeg)

*Original group visual: forward-hedging discussion. The separate hedge calibration should not be conflated with the standalone FX VaR model.*

## Interpretation

Currency forwards reduce sensitivity to exchange-rate movements but introduce forward-rate carry, basis, counterparty and liquidity considerations. “No upfront premium” is not equivalent to “economically costless.” Hedging percentages should reflect actual currency-specific cash flows and natural offsets.

## Implementation and results

[FX modelling code](src/delta_fx_risk.py) · [FX correlation matrix](results/fx_correlation_matrix_20251124_193114.csv) · [Standalone VaR/CVaR output](results/fx_var_cvar_mc_20251124_193114.txt)

## Evidence

Original archive: `Risks/René - Economic Demand & FX Risk/FX/`, with `delta_fx_risk.py`, historical FX tables, Monte Carlo risk outputs and forward-hedging findings. The source archive includes alternative prototype scripts; they should not be presented as one fully reconciled model.
