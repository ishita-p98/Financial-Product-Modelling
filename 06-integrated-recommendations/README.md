# Integrated risk assessment and recommendations

[Back to overview](../README.md)

## Risk prioritisation

**Fuel** is the most visibly material direct operating exposure in the group's analysis, given annual fuel consumption of approximately 4.114bn gallons. **FX** creates meaningful international cash-flow and translation exposure, while **interest rates** affect debt service and refinancing. **Non-fuel costs** matter for margin stability and contract-driven inflation, but the subset simulation should not be mistaken for Delta's full cost base.

## Hedging trade-offs

The group compared a 50% fuel collar and a 40% FX forward hedge. These reduce modelled downside sensitivity but also create costs and trade-offs: lost benefit from favourable fuel prices, forward carry, hedge-basis mismatch and collateral/counterparty exposure.

| Risk | Proposed instrument | Decision criterion |
| --- | --- | --- |
| Fuel-price spikes | 50% purchased-call / sold-put collar | Downside operating-income protection versus surrendered low-price benefit |
| FX fluctuations | 40% currency forwards | Tail-loss reduction versus forward carry and natural offsets |
| Interest rates | Debt-matched interest-rate hedges | Match debt reset dates, fixed/floating mix and refinancing exposure |
| Non-fuel input costs | Operational procurement and budgeting measures | Contract inflation, supplier concentration and cost forecast accuracy |

## What cannot be inferred

The source reports separate VaR/CVaR estimates from models with different exposures, sample windows and assumptions. **These figures must not be added together to claim a consolidated enterprise VaR.** Similarly, an attractive scenario payoff is not a live tradable quote.

## Visual synthesis

![Fuel collar downside protection](../02-fuel-hedging/figures/hedge_risk_reduction.png)

*Original group model: fuel-collar downside-risk comparison. This figure uses the fuel-hedge scenario assumptions, not an aggregated enterprise VaR.*

![FX forward-hedge analysis](../03-fx-risk-and-hedging/figures/fx_hedge.jpeg)

*Original group visual: currency hedging. FX and fuel risk outputs are not additive without a joint portfolio model.*

## Research value

The project illustrates a core financial-engineering principle: hedging should be judged by **cash-flow resilience and risk-adjusted economics**, not solely by expected profit or the size of an isolated VaR number.

*Collaborative coursework based on Group 12's final presentation and archived quantitative work.*
