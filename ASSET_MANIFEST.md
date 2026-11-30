# Quantitative assets and publication checklist

The repository includes six analytical READMEs and **35 curated supporting files**, published in their corresponding case-study folders:

| Folder | Supporting files |
| --- | ---: |
| `01-fuel-price-risk/` | 8 |
| `02-fuel-hedging/` | 5 |
| `03-fx-risk-and-hedging/` | 8 |
| `04-interest-rate-risk/` | 1 |
| `05-non-fuel-input-costs/` | 13 |

The package includes the original group figures, CSV result tables, two selected Python scripts and the interest-rate notebook. It deliberately **excludes** the final presentation, broker reports, 10-K PDF and third-party financial-statement exports to avoid redistributing materials with uncertain rights.

## Verification boundary

- The two included Python scripts passed syntax checks and were executed successfully in GitHub Actions. See [VALIDATION.md](VALIDATION.md) for the numerical checks and calibration limitations.
- The fuel and FX scripts have been rerun; the collar, separate FX hedge, interest-rate and non-fuel models have **not** been independently rerun and reconciled against the presentation.
- Some source findings conflict in risk metrics and units. See the case-study READMEs for model-specific cautions.
- Original charts are now embedded in the case-study READMEs; each chart is labelled by its source and modelling scope.

## Folder structure

Within each case folder, `src/` contains code, `figures/` contains original charts and `results/` contains derived CSV or text outputs. The interest-rate notebook is in `04-interest-rate-risk/notebooks/`.

## Scope

All quantitative materials are group coursework. The charts and tables are historical model outputs, not current risk estimates for Delta Air Lines.
