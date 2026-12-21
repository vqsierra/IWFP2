# Racial and ethnic classification and suicidal ideation estimates

This folder has the code and aggregate results for the article *Examining the implications of racial and ethnic classification for estimates of suicidal ideation among Indigenous high school students in California* (in preparation).

## What the analyses do

Everything here is descriptive. No models are fit.

The paper looks at students in Grades 9–12 in the California Healthy Kids Survey (CHKS) from 2011–12 to 2023–24, and asks what changes when you count American Indian or Alaska Native (AIAN) and Native Hawaiian or Pacific Islander (NHPI) students in two different ways:

- **Single-race:** students who reported AIAN alone or NHPI alone.
- **Any-combination:** students who reported AIAN or NHPI in any racial combination.

In 2020–21 the CHKS race question changed from a single answer to mark all that apply. For each year after that, the paper splits the change in observed prevalence since 2019–20 into two parts. The period component is the change under the single-race definition. The composition component is the gap between the two definitions in that year.

The 95% confidence intervals come from 2,000 bootstrap replicates that resample schools.

## What's in this folder

| Path | What it holds |
|---|---|
| `code/paperA_descriptives.py` | Makes the estimates and cell counts in `output_paperA/`: who is excluded under single-race, prevalence, the comparisons between identity groups, the decomposition and the weighted check, all statewide. |
| `code/paperA_something_else.py` | Makes `output_paperA_something_else/`. It rebuilds the 2020–21 to 2023–24 records from the raw CHKS files and compares two ways of handling the "Something else" race answer (Supplementary Table S2). It stops unless the rebuilt records reproduce the main results. |
| `code/paperA_all_boxes.py` | Makes `output_paperA_all_boxes/`. From the same rebuilt records, it repeats the main results without the students who marked all six race options other than Hispanic or Latinx (Supplementary Table S3), and adds one comparison, AIAN and NHPI against NHPI alone (Table 3 of the paper). It also stops unless the rebuilt records reproduce the main results. |
| `notebooks/IWFP2_PaperA_Figures.ipynb` | Draws Figures 1 and 2, using only the aggregate files in this folder. |
| `output_paperA/` | The estimates with 95% confidence intervals and the cell counts. `figures/` has the two figures as PNG and the data behind them. |
| `output_paperA_something_else/` | Estimates under both "Something else" rules, and counts of the records whose classification depends on it. |
| `output_paperA_all_boxes/` | Estimates with and without the records that marked all six options, and counts of those records by year. |
| `output_uiho/analysis/iwfp2_si_outcome_by_year.csv` | Yearly record and event counts from the larger IWFP2 analysis. The figure notebook reads it. |

Each output folder has its own README.

## Running the code

The three analysis scripts need the CHKS records, which can't be shared (see the main README), and the harmonized files from the larger IWFP2 analysis. So they won't run from this repository alone. They were run with Python 3.14.6, NumPy 2.4.6 and pandas 2.3.3, from a project folder laid out the same way as this one:

```bash
python -I code/paperA_descriptives.py
python -I code/paperA_something_else.py
python -I code/paperA_all_boxes.py
```

To use your own copy of the data, request the CHKS secondary data from WestEd (<https://calschls.org/contact/>), harmonize the years, and replace the placeholder paths and file names at the top of each script. The notes there list the columns each file needs. Run `paperA_descriptives.py` first, because the other two compare their rebuilt records with its results. The scripts won't write into a folder that isn't empty.

The figure notebook only needs the files in this folder. Move `output_paperA/figures/` somewhere else first (the notebook won't write into a folder that isn't empty), then run this from inside `racial-ethnic-classification/`:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/IWFP2_PaperA_Figures.ipynb
```

Besides the PNGs, the notebook writes PDF, SVG and a CMYK TIFF for the journal. The TIFF export uses the Generic CMYK color profile that comes with macOS, and stops if it can't find it.

## Notes

- The estimates are unweighted. The weighted check is in `output_paperA/paperA_estimates.csv`, under the families `weighted`, `wdecomp` and `weight_coverage`.
- The identity groups are survey classifications. They don't measure Tribal citizenship or Indigenous political status.
- These analyses weren't part of the parent project's registered analysis plan (<https://doi.org/10.17605/OSF.IO/RKY9J>), so they're exploratory.
