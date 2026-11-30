# Fuel-price risk | Delta Air Lines

[Back to overview](../README.md)

## Financial exposure

The group used 2024 annual fuel consumption of **4,114 million gallons** and fuel cost of **$10,566 million**. Holding consumption and pass-through fixed, a **$0.10/gallon** increase adds approximately **$411 million** of annual expense. This is a linear sensitivity, not a forecast of actual earnings.

## Historical exposure and simulation charts

![Historical jet-fuel prices](figures/historical_analysis.png)

*Original group chart: historical fuel-price movements and the sample used for calibration.*

![Jet-fuel Monte Carlo simulation](figures/monte_carlo_simulation.png)

*Original group model output: simulated fuel-price uncertainty, not a forecast of realised fuel prices.*

## Risk methodology

The published model uses historical jet-fuel prices for 2022–2024, scenario analysis and a one-year Monte Carlo price simulation. The script was rerun successfully, but its GBM volatility input uses the standard deviation of price levels rather than annualised log-return volatility; this is a calibration limitation. Its stated 95th percentile price is **$5.13/gallon** and the mean of the upper 5% is **$6.53/gallon**. These are **fuel-price quantiles**, not dollar-loss VaR.

| Group scenario | Fuel price | Modelled operating income |
| --- | ---: | ---: |
| Low fuel | $2.00/gal | $11,139m |
| Base | $2.48/gal | $6,794m |
| High fuel | $3.25/gal | −$175m |
| Crisis | $4.00/gal | −$6,963m |

The case illustrates a sharp earnings exposure to fuel prices and limited short-run pass-through to ticket prices.


![Fuel-price scenario comparison](figures/scenario_analysis.png)

*Original group scenario output: fuel-price shocks and associated operating-income sensitivity.*

## Interpretation and limitations

A $1/gallon shock should not be equated mechanically with a $4.1bn **net earnings** decline without allowing for consumption, refining, fares, taxes and other responses. The source findings also contain inconsistent references to base operating income and a roughly $3.20–$3.25 break-even level. The scenario table above preserves the original model outputs rather than asserting a fully reconciled company forecast.

The group discusses passenger demand elasticity, operating leverage, fuel-price volatility and tail outcomes. All estimates are conditional on its historical sample and simulation assumptions.

## Source code and results

[Fuel-risk Python model](src/code_delta_fuel_risk_analysis.py) · [Scenario outputs](results/scenario_results.csv) · [Simulation statistics](results/simulation_statistics.csv)

## Evidence

Original archive: `Risks/Risk Modelling - fuel prices/`, including `code_delta_fuel_risk_analysis.py`, `delta_fuel_data.csv`, `jet_fuel_prices.csv`, `simulation_statistics.csv`, `scenario_results.csv`, and the three historical/simulation/scenario charts.

*Collaborative academic analysis; not a current Delta forecast.*
