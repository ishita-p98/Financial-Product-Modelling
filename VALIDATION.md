# Model validation and reconciliation

## Executed clean-checkout validation

The original fuel-price model and FX simulation were executed successfully in GitHub Actions with the published source code and supplied CSV inputs.

**[Successful model validation run](https://github.com/ishita-p98/Financial-Product-Modelling/actions/runs/46448069385)**

| Component | Result | Verification |
| --- | --- | --- |
| Python source syntax | **Passed** | Both published Python scripts compiled |
| Fuel risk analysis | **Passed** | Original script executed using published Delta and fuel-price CSVs |
| Fuel scenarios | **Passed** | Four scenarios, non-empty simulation statistics, positive fuel costs and operating-income accounting identity |
| Fuel charts | **Passed** | Historical, Monte Carlo and scenario charts regenerated |
| FX Monte Carlo | **Passed** | Original script executed with its internally generated synthetic FX history |
| FX loss VaR / CVaR | **Passed basic checks** | Both metrics parsed and CVaR ≥ VaR ≥ 0 |
| FX charts | **Passed** | Simulated loss-distribution chart generated |
| Fuel collar | **Not independently rerun** | The curated archive contains output CSVs and charts, but not a complete standalone collar pricing engine |
| 40% FX forward hedge | **Not independently rerun** | Saved hedging results are a separate model configuration |
| Interest-rate notebook | **Not independently rerun** | The notebook's original data/workbook dependencies are not all in the curated public package |
| Non-fuel cost simulation | **Not independently rerun** | Derived results are published; full executable source is not included |

## Interpretation of the outputs

### Fuel

The fuel simulation's **$5.13/gallon** 95th-percentile and **$6.53/gallon** conditional tail mean are **price statistics**, not a dollar-denominated portfolio loss VaR. The model uses a GBM process with a drift assumption and fuel-price volatility inferred from the source sample. The original source script uses the standard deviation of *price levels* as its volatility input rather than estimating annualised log-return volatility. The output is reproducible as written but its volatility calibration is not a robust market-risk specification.

### FX

The published FX script generates synthetic 2022–2024 exchange-rate histories and uses them to calibrate a second simulation. **It does not independently validate Delta's real FX exposure.** The source code's projected USD-equivalent exposures sum to $850m, with EUR $500m, GBP $250m and JPY $100m. This differs from some descriptive materials using EUR $400m / GBP $250m / JPY $200m. The code configuration is the one actually executed.

The FX simulation also uses estimated **daily** drift and volatility and then multiplies by a time step of 1/252 in its GBM projection, effectively applying time scaling again. Therefore, its reported **$6.66m VaR** is a reproducible output of that particular implementation, not a fully validated annual FX VaR estimate. The separately reported 40%-forward-hedge **$80.1m → $42.9m** results come from another model and should not be compared as if calibrated identically.

### Fuel collar

The original scenario and tail-risk tables were inspected and remain identified as saved group-model outputs. For example, the published table reports a $4.00/gallon crisis scenario and a lower-tail operating-income improvement from the collar. The complete collar model's option pricing, premium assumptions and hedge payoff implementation were not independently executed.

### Interest-rate and non-fuel models

These are documented as original group research artifacts, not as fully verified numerical models. In particular, the non-fuel subset cost figures must not be interpreted as Delta's consolidated non-fuel operating expense.

## Reproduction

The [GitHub Actions workflow](.github/workflows/validate.yml) installs the required scientific Python libraries, executes the published fuel and FX scripts, checks output invariants and retains generated figures/tables as an Actions artifact. It does not redistribute the group's third-party research reports.

**A successful execution test is not a financial model audit.** The underlying exposure definitions, volatility calibration, data provenance and valuation assumptions require separate review before the results could support real-world hedging decisions.
