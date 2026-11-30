# Fuel hedging | A 50% collar

[Back to overview](../README.md)

## Proposed structure

The group examined a **one-year collar on 50% of annual fuel consumption**, equivalent to approximately **2.057bn gallons**:

- Buy a **$3.50/gallon call** to protect against price spikes.
- Sell a **$2.00/gallon put** to help finance the call.
- Approximate net premium **$0.01/gallon**, or **$20.6m** across the hedged volume.

The structure caps the hedged component's exposure to prices above the call strike but gives up the benefit of falling prices below the put strike. It is not a guaranteed zero-cost or zero-risk hedge in live markets.

## Payoff and hedge design

![Fuel collar payoff diagram](figures/hedge_payoff_diagram.png)

*Original group chart: protection above the call strike and the sacrificed downside benefit below the sold put strike.*

## Reported scenario results

| Fuel price | Unhedged operating income | Hedged operating income |
| --- | ---: | ---: |
| $2.00/gal | $11,139m | $11,093m |
| $2.48/gal | $6,794m | $6,749m |
| $3.25/gal | −$175m | −$220m |
| $4.00/gal | −$6,963m | −$4,746m |

The source reports a **$2.217bn benefit** in the $4.00/gallon crisis scenario and a small cost in the benign scenarios.


![Fuel hedge scenario comparison](figures/hedge_scenario_comparison.png)

*Original group chart: compare unhedged and hedged operating income under identical fuel-price scenarios.*

## Simulated risk metrics

| Operating-income measure | Unhedged | Hedged |
| --- | ---: | ---: |
| Standard deviation | $12.866bn | $8.885bn |
| 5th-percentile operating income | −$17.346bn | −$9.937bn |
| Mean of worst 5% | −$30.495bn | −$16.511bn |

The group's label “VaR” refers here to a **lower operating-income percentile**, not the standard positive loss-VaR convention. The volatility reduction is approximately **30.9%**.


![Fuel hedge risk reduction](figures/hedge_risk_reduction.png)

*Original group chart: modelled downside-risk reduction, conditional on the collar's strikes and premium assumptions.*

[Scenario results](results/hedge_scenario_results.csv) · [Risk metrics](results/hedge_risk_metrics.csv)

## Limitations and practical considerations

The source findings use slightly different net-cost figures across the summary and scenario table; their premium, option payoff and settlement assumptions should be reconciled before live use. Jet-fuel proxy basis, credit exposure, option liquidity, hedge accounting, collateral and roll timing are not fully modelled.

## Evidence

Original archive: `Hedging/For Fuel Risk/`, including `hedge_scenario_results.csv`, `hedge_risk_metrics.csv`, `hedge_payoff_diagram.png`, `hedge_risk_reduction.png` and `hedge_scenario_comparison.png`.
