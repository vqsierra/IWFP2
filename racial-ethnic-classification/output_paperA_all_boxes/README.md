# output_paperA_all_boxes

Do the students who marked every race option change the results? `code/paperA_all_boxes.py` made these files to find out (Supplementary Table S3). It's descriptive like the rest of the paper: no models are fit, and all tables are aggregate.

## Why this check

Since 2020–21 the CHKS race question has been mark all that apply. A student who marks all six race options other than Hispanic or Latinx is counted as both AIAN and NHPI by construction, and marking every option may mean the student wasn't answering seriously. From 2020–21 to 2023–24, 1,538 of the 4,169 students counted as both AIAN and NHPI (36.9%) marked all six, from 24.7% in 2020–21 to 40.9% in 2023–24. Rule A is the paper's rule, which keeps everyone. Rule C leaves these 1,538 records out.

The script rebuilds the 2020–21 to 2023–24 records from the raw CHKS files and checks that, under rule A, they reproduce all 97 shared estimates in `output_paperA/paperA_estimates.csv`, both the points and the bootstrap intervals. They do.

## What the check found

Pooled over 2020–21 to 2023–24, with 95% CIs from 2,000 school-cluster replicates shared by both rules.

| Estimate | Rule A (the paper) | Rule C | C minus A |
|---|---|---|---|
| Records with any AIAN or NHPI | 69,311 | 67,773 | −1,538 |
| Excluded share | 65.9% (64.5–67.2) | 65.1% (63.7–66.5) | −0.77 points (−0.83 to −0.72) |
| Prevalence, excluded | 21.99% | 22.05% | +0.07 (−0.00 to 0.13) |
| Excluded minus retained, pp | 5.91 (5.24–6.59) | 5.97 (5.30–6.66) | +0.07 (−0.00 to 0.13) |
| Prevalence, AIAN and NHPI | 22.14% (20.87–23.35) | 23.34% (21.69–24.80) | +1.20 (0.16–2.18) |
| AIAN and NHPI minus NHPI alone, pp | 6.25 (4.71–7.80) | 7.45 (5.57–9.20) | +1.20 |
| Composition component, 2023–24 | 3.30 (2.61–4.03) | 3.20 (2.51–3.93) | −0.11 (−0.22 to −0.00) |

Prevalence in the retained group, the other multiracial groups and every period component don't change, because none of them include these records. Prevalence among the students who marked all six is 20.1% pooled, and 98.7% of them also marked Hispanic or Latinx.

So the paper's conclusions hold without these records. Leaving them out raises prevalence among students identifying as both AIAN and NHPI, which makes that group's difference from the other groups larger, not smaller.

The comparison of AIAN and NHPI against NHPI alone under rule A (6.25 points) is the one in Table 3 of the paper. It isn't in `output_paperA/`, so this script computes it.

## Files

- `rule_estimates.csv`: every estimate under rules A and C, with the paired C minus A difference, plus the AIAN and NHPI minus NHPI alone comparison.
- `all_boxes_counts.csv`: the students who marked all six options, by year and pooled, among those counted as both AIAN and NHPI, with prevalence inside and outside that group. The number who also marked Hispanic or Latinx is given only for the four years pooled, because in each single year the few who didn't would be under 11.
