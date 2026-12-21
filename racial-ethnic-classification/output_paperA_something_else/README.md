# output_paperA_something_else

Does counting "Something else" as a race change the results? `code/paperA_something_else.py` made these files to find out (Supplementary Table S2). Like the rest of the paper, it's descriptive: no models are fit, and all tables are aggregate.

## Why this check

Since 2020–21 the CHKS race question has been mark all that apply, and "Something else" is one of the options. When the survey files were harmonized, "Something else" was counted as a race, so a student who marked AIAN and "Something else" counts as multiracial and is left out under the single-race definition. That's rule A, the rule the paper uses. Under rule B, "Something else" isn't counted as a race.

The script rebuilds the 2020–21 to 2023–24 records from the raw CHKS files and checks that, under rule A, they reproduce all 97 shared estimates in `output_paperA/paperA_estimates.csv`, both the points and the bootstrap intervals. They do.

## What the check found

**Very few records depend on the coding.** 1,206 of the 45,675 excluded records from 2020–21 to 2023–24 (2.6%) are excluded only because the student marked "Something else" along with AIAN or NHPI. Of these, 863 are AIAN and 343 NHPI, and 606 also marked Hispanic or Latinx. Their pooled ideation prevalence is 20.1%, between the retained (16.1%) and excluded (22.0%) groups.

**Rule B barely moves the estimates.** Pooled over 2020–21 to 2023–24, with 95% CIs from 2,000 school-cluster replicates shared by both rules.

| Estimate | Rule A (the paper) | Rule B | B minus A |
|---|---|---|---|
| Excluded share | 65.9% (64.5–67.2) | 64.2% (62.7–65.5) | −1.74 points (−1.85 to −1.63) |
| Prevalence, retained | 16.08% | 16.27% | +0.19 (0.08–0.31) |
| Prevalence, excluded | 21.99% | 22.04% | +0.05 (−0.01 to 0.11) |
| Excluded minus retained, pp | 5.91 (5.24–6.59) | 5.77 (5.08–6.43) | −0.14 (−0.32 to 0.03) |
| Ratio | 1.37 (1.32–1.42) | 1.35 (1.30–1.41) | −0.013 (−0.027 to −0.0003) |
| Multiracial minus alone, within AIAN | 6.79 (5.85–7.75) | 6.63 (5.68–7.58) | −0.16 (−0.43 to 0.09) |
| Multiracial minus alone, within NHPI | 5.04 (3.99–6.06) | 5.00 (3.96–6.02) | −0.04 (−0.26 to 0.19) |
| AIAN and NHPI minus AIAN alone | 5.96 (4.58–7.35) | 5.71 (4.29–7.12) | −0.25 (−0.41 to −0.11) |
| Composition component, 2023–24 | 3.30 (2.61–4.03) | 3.22 (2.54–3.90) | −0.08 (−0.28 to 0.11) |
| Period component, 2023–24 | −1.75 (−3.28 to −0.29) | −1.67 (−3.20 to −0.25) | +0.08 |

The total change in each year is the same under both rules, because the any-combination group doesn't depend on the rule. The composition component falls by 0.08 to 0.41 points depending on the year (the largest drop is in 2022–23). In 2023–24 it's still larger than the total observed change of 1.55 points. One interval crosses zero under one rule and not the other: the 2022–23 period component is 1.04 (−0.36 to 2.37) under rule A and 1.45 (0.10 to 2.76) under rule B.

So the paper's conclusions don't depend on how "Something else" is coded.

## Files

- `rule_estimates.csv`: every estimate under rules A and B, with the paired B minus A difference.
- `something_else_counts.csv`: records excluded only because of "Something else", pooled over the four years, by AIAN or NHPI and by whether Hispanic or Latinx was marked. Some yearly counts are under 11, so only the pooled counts are here.
