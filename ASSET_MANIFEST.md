# Quantitative assets and publication checklist

The initial repository includes the six analytical READMEs. The curated **Financial-Product-Modelling-assets.zip** package contains **35 supporting files** mapped to the matching folders:

| Folder | Supporting files |
| --- | ---: |
| `01-fuel-price-risk/` | 8 |
| `02-fuel-hedging/` | 5 |
| `03-fx-risk-and-hedging/` | 8 |
| `04-interest-rate-risk/` | 1 |
| `05-non-fuel-input-costs/` | 13 |

The package includes the original group figures, CSV result tables, two selected Python scripts and the interest-rate notebook. It deliberately **excludes** the final presentation, broker reports, 10-K PDF and third-party financial-statement exports to avoid redistributing materials with uncertain rights.

## Verification boundary

- The included Python scripts were checked for syntax.
- The underlying full model suite has **not** been rerun and independently reconciled against the presentation.
- Some source findings conflict in risk metrics and units. See the case-study READMEs for model-specific cautions.
- Charts should be embedded only after their exact image files exist on the GitHub branch.

## Folder structure

Within each case folder, `src/` contains code, `figures/` contains original charts and `results/` contains derived CSV or text outputs. The interest-rate notebook is in `04-interest-rate-risk/notebooks/`.

## Scope

All quantitative materials are group coursework. The charts and tables are historical model outputs, not current risk estimates for Delta Air Lines.
