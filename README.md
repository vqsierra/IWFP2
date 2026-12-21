# Indigenous Wholistic Factors Project 2 (IWFP2)

**Lead Author**: Valentín Quiroz de la Sierra, PhD, MSW <br>
**Tribal Affiliation**: Yo'eme <br>
**Academic Affiliation**: Johns Hopkins Bloomberg School of Public Health, Center for Indigenous Health <br>
**Last updated**: December 2026

## Overview

IWFP2 is the second phase of the Indigenous Wholistic Factors Project. It looks at suicidal ideation among American Indian or Alaska Native (AIAN) and Native Hawaiian or Pacific Islander (NHPI) high school students in California, using the California Healthy Kids Survey (CHKS). The first phase, which used the 2019–20 CHKS, is at [vqsierra/IWFP](https://github.com/vqsierra/IWFP).

The project follows the Indigenous Computational Approach. IWFP2 worked with the Sacramento Native American Health Center and its Native Youth Ambassadors, and the IndigiText Project's IndigiCouncil Youth Research Partners.

IWFP2 has two papers, each with its own folder:

| Folder | Paper | Where it stands |
|---|---|---|
| `racial-ethnic-classification/` | *Examining the implications of racial and ethnic classification for estimates of suicidal ideation among Indigenous high school students in California* | In preparation. The code and aggregate results are in this folder. |
| `prediction-and-equity/` | Prediction and equity | Coming later |

## Repository Contents

```
/racial-ethnic-classification/          # First paper (see its README)
  ├── code/                             # The three analysis scripts
  ├── notebooks/                        # Draws Figures 1 and 2
  ├── output_paperA/                    # Estimates, cell counts, and the figures with their data
  ├── output_paperA_something_else/     # The "Something else" check (Supplementary Table S2)
  ├── output_paperA_all_boxes/          # The all-six-options check (Supplementary Table S3)
  └── output_uiho/analysis/             # Yearly counts the figure notebook reads

/prediction-and-equity/                 # Second paper (placeholder for now)

PROVENANCE.md                           # Where each file came from, with SHA-256 hashes
LICENSE                                 # MIT License (code)
LICENSE-docs.md                         # CC BY 4.0 (text, tables, figures and results)
CITATION.cff                            # Citation information
```

## Data Availability

The CHKS student records came from WestEd and the California Department of Education under a data use agreement. The agreement doesn't allow sharing of the records and permits aggregate reporting only. So there are no student-level or school-level records in this repository. There is only code and aggregate results. Researchers who want the CHKS data can contact WestEd and the California Department of Education at https://calschls.org/contact/.

## Open Science Framework

The parent project's analysis plan is registered on OSF at [doi.org/10.17605/OSF.IO/RKY9J](https://doi.org/10.17605/OSF.IO/RKY9J). The analyses in `racial-ethnic-classification/` weren't part of that plan, so please read them as exploratory.

## License

The code is under the MIT License (see `LICENSE`). The tables, figures, results and documents are under the Creative Commons Attribution 4.0 International license (see `LICENSE-docs.md`).

## Citation

Please cite the article that reports these analyses. The full reference will be added here when the preprint is posted.

## Contact

Valentín Quiroz de la Sierra, Center for Indigenous Health, Johns Hopkins Bloomberg School of Public Health. Questions about the code or the results are welcome as issues on this repository.
