# Do R&D Tax Incentives Stimulate Digital Innovation?

**Causal panel analysis of 38 OECD countries (2015–2020)** · Master's thesis in Data Analytics, University of Fribourg (2026)

Governments across the OECD spend billions on R&D tax incentives, partly to boost digital innovation. Evidence that these incentives raise R&D *spending* is strong. Whether they produce more *innovation output* is much less clear. This project tests that link for digital technologies, using ICT patent applications at the European Patent Office as the outcome.

![Robustness of the main estimate](figures/robustness_effect1.png)

## Key findings

- **The preferred estimate is negative and significant.** With the dynamic DiD estimator, a 1 percentage point increase in R&D tax support (as a share of GDP) is associated with about a **26% decrease in ICT patents per capita** in the following period (Effect_1 = −0.260, bootstrap SE 0.115, 95% CI −0.486 to −0.034).
- **The result holds across specifications.** It is stable across control sets and when dropping the USA, Japan or the UK one at a time. It becomes insignificant when the smallest patent economies are dropped or the outcome is changed to ICT share of patents.
- **Data construction changes the conclusion.** An earlier version of the pipeline zero-filled missing pre-2015 treatment data and averaged patents across patent offices, and it produced a *positive* coefficient. Correcting both issues reverses the sign.
- **Interpretation:** this is a short-run association, not proof that tax incentives harm innovation. It is consistent with firms reallocating R&D effort, with patent pipelines that take years to fill, or with digital innovation that is protected by means other than patents.

## Data

| Variable | Role | Source |
|---|---|---|
| RDTAX: implied tax support for business R&D (% of GDP) | Treatment | OECD R&D Tax Incentives |
| ICT patent applications per million inhabitants (log) | Outcome | OECD Patents by technology (EPO) |
| Business R&D intensity (BERD, % of GDP) | Control | OECD MSTI |
| Fixed broadband subscriptions per 100 inhabitants | Control | OECD Broadband statistics |
| GDP per capita (log), population | Control / scaling | World Bank WDI |

The final panel covers 38 countries × 6 years (226 observations). Download links and file names are in [`data/README.md`](data/README.md).

## Methods

1. **Data pipeline (pandas).** Filter, reshape and merge six OECD and World Bank sources into a country-year panel. Missing BERD years (biennial reporters) are filled by linear interpolation within each country and flagged.
2. **Benchmark: two-way fixed effects** (`linearmodels.PanelOLS`) with contemporaneous, lagged and lead (placebo) specifications and country-clustered SEs. A joint dynamic TWFE model was **rejected** after VIF diagnostics showed severe multicollinearity (VIFs of 24–87).
3. **Preferred model: dynamic Difference-in-Differences** with `did_multiplegt_dyn` (de Chaisemartin & D'Haultfœuille). It handles heterogeneous effects and continuous treatment, uses 50 bootstrap replications and clusters by country. It is estimated on the 31 countries whose treatment varies within the sample.
4. **Robustness:** alternative control sets, an alternative outcome (ICT share of patents), leave-one-out exclusion of large economies, and exclusion of the smallest patent economies.

## Results

| Specification | Effect_1 | SE | 95% CI | Significant (5%) |
|---|---:|---:|---|:---:|
| **Preferred (full controls)** | **−0.260** | 0.115 | −0.486 to −0.034 | ✅ |
| No controls | −0.271 | 0.120 | −0.507 to −0.035 | ✅ |
| BERD only | −0.271 | 0.120 | −0.507 to −0.035 | ✅ |
| Broadband and GDP only | −0.260 | 0.115 | −0.486 to −0.034 | ✅ |
| ICT share outcome | −0.032 | 0.022 | −0.076 to 0.012 | ❌ |
| Excl. smallest patent economies | −0.188 | 0.217 | −0.613 to 0.237 | ❌ |
| Excl. USA | −0.258 | 0.119 | −0.491 to −0.024 | ✅ |
| Excl. JPN | −0.286 | 0.120 | −0.521 to −0.051 | ✅ |
| Excl. GBR | −0.235 | 0.119 | −0.467 to −0.002 | ✅ |
| Excl. FRA | −0.221 | 0.116 | −0.448 to 0.007 | Borderline |

Also available as a CSV: [`results/robustness_summary.csv`](results/robustness_summary.csv)

## Repository structure

```
├── notebooks/
│   └── thesis_analysis.ipynb      # full pipeline: data → panel → TWFE → DiD → robustness
├── data/
│   ├── README.md                  # sources and expected file names
│   └── raw/                       # raw OECD and World Bank CSVs
├── results/
│   └── robustness_summary.csv
├── figures/
│   └── robustness_effect1.png
├── scripts/
│   ├── plot_robustness.py         # builds the coefficient plot
│   └── patch_did_multiplegt_dyn.py
├── thesis/
│   └── Master_Thesis_2026_Kwaku_Adou.pdf
└── requirements.txt
```

## How to reproduce

```bash
pip install -r requirements.txt
python scripts/patch_did_multiplegt_dyn.py   # compatibility fix, see below
# put the raw CSVs in data/raw/ (see data/README.md)
jupyter notebook notebooks/thesis_analysis.ipynb
```

**Compatibility note:** `did_multiplegt_dyn` 0.0.9 combined with `polars` 0.20.31 crashes on columns with a null dtype. The patch script casts those columns to `Float64` before the NaN checks.

## Limitations

- A short panel (6 years) means only a one-period dynamic effect can be identified, so long-run effects are out of reach.
- There is no formal parallel-trends test, so the estimate is best read as a well-identified short-run *association*.
- Patents miss a large share of digital innovation (software, platforms, data-driven services).

## Thesis

Full text: [`thesis/Master_Thesis_2026_Kwaku_Adou.pdf`](thesis/Master_Thesis_2026_Kwaku_Adou.pdf). Supervised by Prof. Dr. Martin Huber (Applied Econometrics and Policy Evaluation), University of Fribourg.

**Author:** Kwaku Adou · MSc Data Analytics, University of Fribourg
