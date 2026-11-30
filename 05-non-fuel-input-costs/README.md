# Non-fuel operating-cost risk

[Back to overview](../README.md)

## Scope

The group examined labour, maintenance, airport fees, depreciation, aircraft rentals, materials and other input costs, using historical category observations, correlation estimates, deterministic scenarios and Monte Carlo simulations.


![Historical non-fuel input costs](figures/historical_input_costs.png)

*Original group chart: selected non-fuel operating-cost categories, not the complete consolidated cost base.*

![Non-fuel cost correlation heatmap](figures/input_costs_corr_heatmap.png)

*Original group chart: sample correlations, potentially unstable with few observations.*

## Reported outputs

The source's modelling subset reports a **$131m base cost**, simulated mean approximately **$160m–$163m**, and a 95th-percentile cost near **$277m**.

**Important scope qualification:** these figures are **not a credible total for all of Delta's consolidated non-fuel operating costs**. The archive's own findings describe broad cost categories while its numerical model appears to operate on a much smaller subset or different units. We therefore preserve the results as *modelled subset outputs* and do not claim that total non-fuel cost risk is negligible relative to Delta's full financial statements.


![Non-fuel input-cost scenarios](figures/scenario_analysis.png)

*Original group chart: deterministic cost stress scenarios.*

![Simulated non-fuel input costs](figures/simulated_total_input_costs.png)

*Original group Monte Carlo output: subset cost simulation, not Delta's full non-fuel expense forecast.*

## Interpretation

Contract renegotiations, inflation and maintenance events can cause step changes rather than smoothly distributed shocks. Correlations inferred from only a few annual observations can be unstable or mechanically equal to ±1.

## Results

[Historical category data](results/historical_input_costs_clean.csv) · [Scenario table](results/scenario_results.csv) · [Simulation statistics](results/simulation_statistics_total_input.csv)

## Evidence

Original archive: `Risks/Risk Modelling - Input Costs (non fuel)/outputs/`, including historical data, scenario results, correlation matrix, volatility estimates, simulation tables and six charts.

## Model limitations

The category definitions, accounting units and mapping to the income statement must be reconciled before the output is used for enterprise-wide risk aggregation. This is a particularly important qualification for recruiters evaluating quantitative judgement.
