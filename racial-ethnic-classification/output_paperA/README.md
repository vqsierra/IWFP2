# output_paperA

The descriptive estimates for the paper. `code/paperA_descriptives.py` made the two tables here, and `notebooks/IWFP2_PaperA_Figures.ipynb` made the figures. No models are fit.

## How the estimates were made

The script reads the two harmonized CHKS files from the larger IWFP2 analysis. The urban file covers counties in the service areas of urban Indian health organizations (UIHO), and the nonurban file covers the rest of the state. The estimates combine the two.

**Confidence intervals.** 2,000 bootstrap replicates (seed 1533) that resample schools with replacement across the whole state. When a school is drawn, its records from every year come along together. The urban and nonurban split plays no part in the intervals.

## Files

| File | What it holds |
|---|---|
| `paperA_estimates.csv` | 135 statewide estimates, each with a 95% percentile interval and the number of valid bootstrap draws. |
| `paperA_cell_counts.csv` | Records, events, schools and weight totals by urban or nonurban file, year and identity group. |
| `figures/` | Figures 1 and 2 as PNG (600 dpi), and the data each one plots (`figure1_data.csv`, `figure2_data.csv`). The notebook draws them from `paperA_estimates.csv` and the yearly counts in `../output_uiho/analysis/`. |

The `estimate` column names each estimate as parts joined by `|`. The first part (also in the `family` column) says what kind it is:

- `recent_pooled` and a year such as `2020-2021`: eligibility, prevalence and comparisons, pooled over 2020–21 to 2023–24 or for one year.
- `decomp`: the period and composition components and the total change since 2019–20.
- `weighted`, `wdecomp` and `weight_coverage`: the weighted check.

Prevalence and shares are proportions (0.16 means 16%), so differences are in proportion units too.

## About the weights

`weight_final` is the CHKS school sampling weight, or the classroom sampling weight when there's no school weight. It equals 1 for more than 98% of urban records and for every nonurban record from 2019–20 to 2023–24, and it's missing altogether in 2022–23. It only corrects for sampling within schools, not for which districts chose to take part in the survey, so the paper's main estimates are unweighted and the weighted ones are a sensitivity analysis (Supplementary Table S1).
