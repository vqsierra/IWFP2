# Where these files come from

The analyses were run in a private project folder, next to data that can't be shared. Every file under `racial-ethnic-classification/` is a copy of a file from that folder, at the same path, except the scripts and the READMEs, which were written for this repository.

**The scripts.** The three scripts in `code/` are shorter versions of the ones used for the paper. The originals also compared their inputs and some results with files from the larger IWFP2 analysis that aren't public, and those steps are left out here. The estimates are computed the same way: run on the same data with the same seed, the scripts here give the same tables as the originals.

**The other files.** Most are byte for byte. The ones with a change listed under "What changed" differ in these ways only:

- **Notes and comments rewritten for readers** (the notebook): the explanations were rewritten so they make sense outside the project, and one label in the small manifest it writes was reworded. The code and the stored outputs are otherwise unchanged.
- **Count tables cut down:** so that no count under 11 records can be worked out by subtracting one published number from another, the "Something else" counts keep only the four years pooled, and the all-six-options counts leave out the yearly number of those records that also marked Hispanic or Latinx (the pooled number stays).

| File | What changed | SHA-256 of the copy that ran | SHA-256 here |
|---|---|---|---|
| `racial-ethnic-classification/notebooks/IWFP2_PaperA_Figures.ipynb` | notes and comments rewritten for readers; one manifest label reworded | `86ff003354e8af79…` | `e093b87138f533fb…` |
| `racial-ethnic-classification/output_paperA/paperA_estimates.csv` | nothing | `0cf8d73eac2e3b9d…` | `0cf8d73eac2e3b9d…` |
| `racial-ethnic-classification/output_paperA/paperA_cell_counts.csv` | nothing | `d7a40c0dc6ecf77b…` | `d7a40c0dc6ecf77b…` |
| `racial-ethnic-classification/output_paperA/figures/figure1_data.csv` | nothing | `017702c2f1f7745c…` | `017702c2f1f7745c…` |
| `racial-ethnic-classification/output_paperA/figures/figure1_prevalence_by_year.png` | nothing | `ae5ebef7bef3eef0…` | `ae5ebef7bef3eef0…` |
| `racial-ethnic-classification/output_paperA/figures/figure2_data.csv` | nothing | `69f8e36a3f5e1584…` | `69f8e36a3f5e1584…` |
| `racial-ethnic-classification/output_paperA/figures/figure2_decomposition.png` | nothing | `8d1bd5a8d8fb1aee…` | `8d1bd5a8d8fb1aee…` |
| `racial-ethnic-classification/output_paperA_something_else/rule_estimates.csv` | nothing | `160dec785751589f…` | `160dec785751589f…` |
| `racial-ethnic-classification/output_paperA_something_else/something_else_counts.csv` | pooled rows only (the rows Supplementary Table S2 reports); two bookkeeping columns removed | `eb47a950eea8eb67…` | `32d32053192baa47…` |
| `racial-ethnic-classification/output_paperA_all_boxes/rule_estimates.csv` | nothing | `1e3e9706dd0d5628…` | `1e3e9706dd0d5628…` |
| `racial-ethnic-classification/output_paperA_all_boxes/all_boxes_counts.csv` | by-year count of records also marking Hispanic or Latinx removed (pooled count kept); one bookkeeping column removed | `8153a35767e9b4b1…` | `428b778234c59935…` |
| `racial-ethnic-classification/output_uiho/analysis/iwfp2_si_outcome_by_year.csv` | nothing | `83c30a2606b9319e…` | `83c30a2606b9319e…` |

This repository leaves out the files that only check the work against data readers can't have: the sample-count check, the reproduction-check tables and the run manifests (they list local folders and computer details). It also leaves out the PDF, SVG and TIFF copies of the figures, which the notebook writes again when it runs.
