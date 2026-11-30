# Financial Product Modelling | Delta Air Lines

**Group 12 · Applied corporate risk modelling and hedging**

A collaborative case study of Delta Air Lines, examining the financial impact of fuel prices, foreign exchange, interest rates, non-fuel operating costs and airline demand. The analysis combines historical company disclosures, scenario modelling, Monte Carlo simulations and proposed hedging strategies.

## Case-study navigation

| Research area | Question | Key methods |
| --- | --- | --- |
| [Fuel-price risk](01-fuel-price-risk/README.md) | How do fuel-price shocks affect operating income? | Historical volatility, scenarios, Monte Carlo, tail risk |
| [Fuel hedging](02-fuel-hedging/README.md) | How much downside protection does a collar provide? | 50% collar, scenario payoffs, operating-income VaR |
| [FX risk and hedging](03-fx-risk-and-hedging/README.md) | How do currency exposures translate into downside risk? | EUR/GBP/JPY exposures, GBM, forward hedging |
| [Interest-rate risk](04-interest-rate-risk/README.md) | How do debt structure and interest rates affect funding risk? | Debt sensitivity and rate-risk modelling |
| [Non-fuel costs](05-non-fuel-input-costs/README.md) | Which operating expenses create inflation and margin pressure? | Correlations, scenarios, simulated costs |
| [Integrated interpretation](06-integrated-recommendations/README.md) | Which risks deserve priority and how should they be managed? | Risk prioritization, model limitations, hedge trade-offs |

## Selected group-model outputs

- **Fuel:** 2024 fuel consumption of approximately **4.114 billion gallons** makes a $0.10/gallon change worth about **$411 million** in annual fuel expense, holding consumption constant.
- **Fuel collar:** the group's 50% hedge with a $2.00 put sold and a $3.50 call purchased reduced simulated operating-income volatility from **$12.866bn to $8.885bn** in its stated run.
- **FX:** a separate **40% forward-hedge** scenario reduced simulated 95% loss VaR from **$80.1m to $42.9m**. This is **not the same calibration** as the earlier unhedged FX analysis reporting $6.66m VaR.
- **Non-fuel costs:** scenario and Monte Carlo results were generated, but some reported category totals are not consistent with Delta's full consolidated non-fuel operating expenses; see the limitations.

These are **coursework model outputs**, not Delta's internal risk measures or current investment recommendations. The source documents contain different modelling assumptions and some unreconciled figures. They are labelled by model and configuration rather than combined into a false single enterprise VaR.

## Evidence and reproducibility

The underlying archive includes the final Group 12 presentation, case brief, 2024 Delta 10-K, financial-statement exports, modelling notebooks, Python scripts, CSV outputs and charts. The public repository is being curated to exclude redundant drafts, broker research and restricted third-party source files.

**Publication status:** the curated group code, result tables, interest-rate notebook and original figures are published in the relevant case-study folders. The published fuel-price and FX Python models **have been rerun successfully** in GitHub Actions; the collar, separate FX forward hedge, interest-rate notebook and non-fuel cost simulation remain saved group outputs rather than independently executed models. See [model validation and calibration caveats](VALIDATION.md).

## Acknowledgements

This project was developed collaboratively as part of the *Financial Product Modelling* course. Thanks to all group project collaborators for their contributions. 

## Disclaimer

Historical academic analysis using a fictionalised risk-management mandate for a real company. It is not investment, hedging or accounting advice.
