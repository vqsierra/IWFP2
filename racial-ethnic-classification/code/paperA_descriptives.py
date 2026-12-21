"""Descriptive estimates for the racial and ethnic classification paper (IWFP2).

No models are fit. The script reads the harmonized CHKS files and computes the paper's
estimates: who is excluded under the single-race definition, prevalence, identity-group
contrasts, the decomposition and the weighted check. The 95% intervals come from 2,000
bootstrap replicates that resample schools across the whole state.

It writes two tables to output_paperA/, and won't write into a folder that isn't empty.

Run it from the project folder, after setting the file paths below:
    python -I code/paperA_descriptives.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "output_paperA"

# The harmonized CHKS files, which can't be shared. To rerun the analysis, request the CHKS
# secondary data from WestEd (https://calschls.org/contact/), harmonize the years, and put the
# paths to the two files here. "urban" holds schools in counties served by urban Indian health
# organizations and "nonurban" holds the rest of the state; the estimates combine them.
# Each file has one row per AIAN or NHPI student in Grades 9-12, with these columns:
#   year           survey year, such as 2020-2021
#   schlno         the CHKS pseudo school ID
#   si             past-year suicidal ideation (1 yes, 0 no, blank if missing)
#   aian_any, nhpi_any       1 if the student marked AIAN or NHPI, alone or with other races
#   aian_alone, nhpi_alone   1 if AIAN or NHPI was the only race marked
#   weight_final   the CHKS sampling weight (blank in 2022-23, which has none)
HARMONIZED = {
    "urban": Path("path/to/harmonized_urban.csv"),
    "nonurban": Path("path/to/harmonized_nonurban.csv"),
}

N_BOOT = 2000
SEED = 1533
BASELINE_YEAR = "2019-2020"
RECENT_YEARS = ["2020-2021", "2021-2022", "2022-2023", "2023-2024"]
GROUPS = ["AIAN alone", "AIAN multiracial without NHPI", "AIAN and NHPI", "NHPI alone",
          "NHPI multiracial without AIAN"]
SINGLE = ["AIAN alone", "NHPI alone"]
MULTI = ["AIAN multiracial without NHPI", "AIAN and NHPI", "NHPI multiracial without AIAN"]
CONTRASTS = {
    "excluded_minus_retained": (MULTI, SINGLE),
    "multiracial_minus_alone_within_AIAN_excluding_dual": (["AIAN multiracial without NHPI"], ["AIAN alone"]),
    "multiracial_minus_alone_within_NHPI_excluding_dual": (["NHPI multiracial without AIAN"], ["NHPI alone"]),
    "dual_minus_AIAN_alone": (["AIAN and NHPI"], ["AIAN alone"]),
    "NHPI_minus_AIAN_among_single_race": (["NHPI alone"], ["AIAN alone"]),
    "NHPI_minus_AIAN_among_multiracial_excluding_dual": (["NHPI multiracial without AIAN"], ["AIAN multiracial without NHPI"]),
}

if OUT.exists() and any(OUT.iterdir()):
    raise SystemExit(f"STOP: {OUT} is not empty; move it aside before rerunning")

# ---------------------------------------------------------------- read the data
cols = ["year", "si", "schlno", "aian_any", "nhpi_any", "aian_alone", "nhpi_alone", "weight_final"]
frames = []
for stratum, path in HARMONIZED.items():
    d = pd.read_csv(path, low_memory=False, usecols=cols)
    d["stratum"] = stratum
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
df["si"] = pd.to_numeric(df["si"], errors="coerce")
df = df[df["si"].notna()].copy()
df["si"] = df["si"].astype(int)

# Sort the 2020-21 to 2023-24 records (mark-all-that-apply race item) into five identity groups
# that don't overlap. The 2019-20 records (single-answer item) are the baseline.
recent = df[df["year"].isin(RECENT_YEARS)].copy()
flags = ["aian_any", "nhpi_any", "aian_alone", "nhpi_alone"]
for c in flags:
    recent[c] = pd.to_numeric(recent[c], errors="raise").fillna(0).astype(int)
a, h, aa, hh = [recent[c].eq(1) for c in flags]
recent["group"] = np.select([aa, a & ~h & ~aa, a & h, hh, h & ~a & ~hh], GROUPS, default="UNCLASSIFIED")
if recent["group"].eq("UNCLASSIFIED").any():
    raise SystemExit("STOP: some records don't fit any identity group")
base = df[df["year"].eq(BASELINE_YEAR)].copy()
base["group"] = "baseline_single"
work = pd.concat([recent, base], ignore_index=True)

# Every record needs a school, because the bootstrap resamples schools.
if work["schlno"].isna().any():
    raise SystemExit("STOP: some records have no school ID")
work["cluster"] = work["stratum"] + "|" + work["schlno"].astype(str)
w = pd.to_numeric(work["weight_final"], errors="coerce")
work["w"] = w.fillna(0.0)
work["wy"] = (w * work["si"]).where(w.notna(), 0.0)
work["w_obs"] = w.notna().astype(int)

# ---------------------------------------------------------------- totals by school and cell
# One row per school and one column per cell: year by identity group, plus the 2019-20 baseline.
# Every estimate is a function of these totals, so a bootstrap replicate only has to add up the
# rows of the schools it draws.
cells = [(y, g) for y in RECENT_YEARS for g in GROUPS] + [(BASELINE_YEAR, "baseline_single")]
cell_index = {c: i for i, c in enumerate(cells)}
work["cell"] = [cell_index[(y, g)] for y, g in zip(work["year"], work["group"])]
clusters = work["cluster"].drop_duplicates().reset_index(drop=True)
work["k"] = work["cluster"].map({c: i for i, c in enumerate(clusters)})
K, C = len(clusters), len(cells)


def scatter(column):
    arr = np.zeros((K, C))
    np.add.at(arr, (work["k"].to_numpy(), work["cell"].to_numpy()), work[column].to_numpy(dtype=float))
    return arr


work["one"] = 1.0
TOTALS = [scatter(c) for c in ["one", "si", "w", "wy", "w_obs"]]


def cidx(years, groups):
    return [cell_index[(y, g)] for y in years for g in groups]


def rate(num, den, ids):
    d = den[ids].sum()
    return num[ids].sum() / d if d > 0 else np.nan


def share_left_out(n, kept, everyone):
    d = n[everyone].sum()
    return 1 - n[kept].sum() / d if d > 0 else np.nan


def stats_from(n, e, wn, we, wobs):
    """Compute every estimate from cell totals: records, events, weights, weighted events and
    records with a weight. Works the same way on the observed data and on a bootstrap replicate."""
    out = {}
    for label, years in [("recent_pooled", RECENT_YEARS)] + [(y, [y]) for y in RECENT_YEARS]:
        everyone, single, multi = cidx(years, GROUPS), cidx(years, SINGLE), cidx(years, MULTI)
        out[f"{label}|n_any"] = n[everyone].sum()
        out[f"{label}|excluded_share"] = share_left_out(n, single, everyone)
        out[f"{label}|prev_any"] = rate(e, n, everyone)
        out[f"{label}|prev_retained"] = rate(e, n, single)
        out[f"{label}|prev_excluded"] = rate(e, n, multi)
        out[f"{label}|ratio_excluded_to_retained"] = out[f"{label}|prev_excluded"] / out[f"{label}|prev_retained"]
        for g in GROUPS:
            out[f"{label}|prev|{g}"] = rate(e, n, cidx(years, [g]))
        for name, (left, right) in CONTRASTS.items():
            out[f"{label}|contrast|{name}"] = rate(e, n, cidx(years, left)) - rate(e, n, cidx(years, right))
    b = [cell_index[(BASELINE_YEAR, "baseline_single")]]
    for y in RECENT_YEARS:
        everyone, single, multi = cidx([y], GROUPS), cidx([y], SINGLE), cidx([y], MULTI)
        # Period: change under the single-race definition. Composition: the gap between the two
        # definitions in that year. The two add up to the total change since 2019-20.
        out[f"decomp|{y}|period"] = rate(e, n, single) - rate(e, n, b)
        out[f"decomp|{y}|composition"] = rate(e, n, everyone) - rate(e, n, single)
        out[f"decomp|{y}|total"] = rate(e, n, everyone) - rate(e, n, b)
        # The weighted check. These come out missing in 2022-23, the year with no weights.
        out[f"wdecomp|{y}|period"] = rate(we, wn, single) - rate(we, wn, b)
        out[f"wdecomp|{y}|composition"] = rate(we, wn, everyone) - rate(we, wn, single)
        out[f"wdecomp|{y}|total"] = rate(we, wn, everyone) - rate(we, wn, b)
        out[f"weighted|{y}|excluded_share"] = share_left_out(wn, single, everyone)
        out[f"weighted|{y}|prev_retained"] = rate(we, wn, single)
        out[f"weighted|{y}|prev_excluded"] = rate(we, wn, multi)
        out[f"weighted|{y}|excluded_minus_retained"] = rate(we, wn, multi) - rate(we, wn, single)
        out[f"weight_coverage|{y}"] = wobs[everyone].sum() / n[everyone].sum()
    # Pool the three years that have weights.
    label, years = "weighted_years_pooled", [y for y in RECENT_YEARS if y != "2022-2023"]
    everyone, single, multi = cidx(years, GROUPS), cidx(years, SINGLE), cidx(years, MULTI)
    out[f"weighted|{label}|excluded_share"] = share_left_out(wn, single, everyone)
    out[f"weighted|{label}|prev_retained"] = rate(we, wn, single)
    out[f"weighted|{label}|prev_excluded"] = rate(we, wn, multi)
    out[f"weighted|{label}|excluded_minus_retained"] = rate(we, wn, multi) - rate(we, wn, single)
    out[f"unweighted|{label}|excluded_minus_retained"] = rate(e, n, multi) - rate(e, n, single)
    out[f"weight_coverage|{label}"] = wobs[everyone].sum() / n[everyone].sum()
    return out


# ---------------------------------------------------------------- estimates and bootstrap intervals
# Draw schools with replacement from the whole state. A school that is drawn brings all of its
# records from every year, which keeps the dependence within schools over time.
points = stats_from(*[t.sum(axis=0) for t in TOTALS])
rng = np.random.default_rng(SEED)
draws = {k: np.empty(N_BOOT) for k in points}
for b in range(N_BOOT):
    drawn = rng.choice(np.arange(K), size=K, replace=True)
    for k, v in stats_from(*[t[drawn].sum(axis=0) for t in TOTALS]).items():
        draws[k][b] = v

rows = []
for k, v in points.items():
    d = draws[k][np.isfinite(draws[k])]
    rows.append({"scope": "statewide", "estimate": k, "point": float(v),
                 "lower_95": float(np.quantile(d, 0.025)) if len(d) else np.nan,
                 "upper_95": float(np.quantile(d, 0.975)) if len(d) else np.nan,
                 "valid_draws": len(d), "family": k.split("|")[0]})

# ---------------------------------------------------------------- write the outputs
OUT.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(OUT / "paperA_estimates.csv", index=False)
counts = (work.groupby(["stratum", "year", "group"]).agg(n=("si", "size"), events=("si", "sum"),
          schools=("schlno", "nunique"), weighted_n=("w", "sum"), weight_observed=("w_obs", "sum"))
          .reset_index())
counts.to_csv(OUT / "paperA_cell_counts.csv", index=False)
print(f"Wrote {len(rows)} estimates to {OUT}")
