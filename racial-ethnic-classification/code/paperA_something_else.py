"""Does counting "Something else" as a race change the paper's results? (Supplementary Table S2)

No models are fit. Since 2020-21 the CHKS race item has been mark all that apply, and "Something
else" is one of the boxes. Rule A counts it as a race, so a student who marks AIAN and "Something
else" is multiracial. That's the rule the paper uses. Rule B doesn't count it.

The harmonized files no longer carry the separate race boxes, so the script rebuilds the 2020-21
to 2023-24 records from the raw CHKS files, checks that rule A gives the paper's main estimates
again, and re-estimates them under rule B with the same school bootstrap.

It writes two tables to output_paperA_something_else/, and won't write into a folder that isn't
empty. Run paperA_descriptives.py first, set the file paths below, then from the project folder:
    python -I code/paperA_something_else.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
MAIN = PROJECT / "output_paperA" / "paperA_estimates.csv"  # made by paperA_descriptives.py; run that first
OUT = PROJECT / "output_paperA_something_else"

# The harmonized CHKS files, the same two as in paperA_descriptives.py (described there).
HARMONIZED = {
    "urban": Path("path/to/harmonized_urban.csv"),
    "nonurban": Path("path/to/harmonized_nonurban.csv"),
}

# The raw CHKS files from WestEd, which can't be shared. To plug them in:
#   1. request the statewide CHKS secondary data from WestEd (https://calschls.org/contact/),
#      as Stata .dta files, one per school year;
#   2. put the four files in one folder and point RAW_DIR at it;
#   3. replace each file name below with the name of your file for that year.
# The second item in each pair is that file's variable for past-year suicidal ideation. Check it
# against the codebook that comes with the data, because the names can change between releases.
RAW_DIR = Path("path/to/chks_files")
RAW = {
    "2020-2021": ("chks_2020_21.dta", "a154_a142"),
    "2021-2022": ("chks_2021_22.dta", "a158_a151"),
    "2022-2023": ("chks_2022_23.dta", "a151_a144"),
    "2023-2024": ("chks_2023_24.dta", "a154_a147"),
}

N_BOOT = 2000
SEED = 1533  # the same seed as paperA_descriptives.py, so the bootstrap draws match
BASELINE_YEAR = "2019-2020"
RECENT_YEARS = list(RAW)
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


def groups_of(aian, nhpi, n_races):
    """Sort records into the five identity groups from the AIAN and NHPI boxes and the number of races."""
    alone = n_races.eq(1)
    return np.select([aian & alone, aian & ~nhpi, aian & nhpi, nhpi & alone], GROUPS[:4], default=GROUPS[4])


# ---------------------------------------------------------------- harmonized records, for the 2019-20 baseline and the schools
cols = ["year", "si", "schlno", "aian_any", "nhpi_any", "aian_alone", "nhpi_alone"]
frames = []
for stratum, path in HARMONIZED.items():
    d = pd.read_csv(path, low_memory=False, usecols=cols)
    d["cluster"] = stratum + "|" + d["schlno"].astype(str)
    frames.append(d)
harm = pd.concat(frames, ignore_index=True)
harm["si"] = pd.to_numeric(harm["si"], errors="coerce")
harm = harm[harm["si"].notna()]
harm["schlno"] = pd.to_numeric(harm["schlno"])
recent = harm[harm["year"].isin(RECENT_YEARS)]
base = harm[harm["year"].eq(BASELINE_YEAR)].assign(group="baseline_single")
clusters = pd.concat([recent, base])[["schlno", "cluster"]].drop_duplicates()
k_of = {c: i for i, c in enumerate(clusters["cluster"])}
school_cluster = clusters.drop_duplicates("schlno").set_index("schlno")["cluster"]
K = len(clusters)

# ---------------------------------------------------------------- rebuild 2020-21 to 2023-24 from the raw CHKS files
# Keep records the survey didn't reject (rejectx == 1), in Grades 9-12, that marked AIAN (a6a) or
# NHPI (a6e). The other boxes are Asian or Asian American, Black or African American, White, and
# "Something else" (a6g), plus Hispanic or Latinx (a6d), which isn't counted as a race.
RACE_BOXES = ["a6a", "a6b", "a6c", "a6e", "a6f", "a6g"]
frames = []
for year, (name, si_item) in RAW.items():
    use = ["rejectx", "grade", "schlno", "a6d", si_item] + RACE_BOXES
    with pd.read_stata(RAW_DIR / name, columns=use, convert_categoricals=False, chunksize=250_000) as reader:
        for d in reader:
            d = d[d["rejectx"].eq(1) & d["grade"].isin([9, 10, 11, 12]) & (d["a6a"].eq(1) | d["a6e"].eq(1))]
            frames.append(pd.DataFrame({
                "year": year, "schlno": pd.to_numeric(d["schlno"], errors="coerce"),
                "si": d[si_item].map({1: 0, 2: 1}),  # 1 is no and 2 is yes; anything else is missing
                "aian": d["a6a"].eq(1), "nhpi": d["a6e"].eq(1), "hisp": d["a6d"].eq(1),
                "n_races": d[RACE_BOXES].fillna(0).sum(axis=1),
                "n_races_b": d[RACE_BOXES].drop(columns="a6g").fillna(0).sum(axis=1),
            }))
raw = pd.concat(frames, ignore_index=True)
# Schools that aren't in the harmonized files (for example, a school with no county) are left out.
raw["cluster"] = raw["schlno"].map(school_cluster)
raw = raw[raw["si"].notna() & raw["cluster"].notna()].copy()
raw["si"] = raw["si"].astype(int)
raw["group_A"] = groups_of(raw["aian"], raw["nhpi"], raw["n_races"])
raw["group_B"] = groups_of(raw["aian"], raw["nhpi"], raw["n_races_b"])


# ---------------------------------------------------------------- estimates under both rules
cells = [(y, g) for y in RECENT_YEARS for g in GROUPS] + [(BASELINE_YEAR, "baseline_single")]
cell_index = {c: i for i, c in enumerate(cells)}


def totals(frame, group):
    """Records and events by school (rows) and year-by-group cell (columns), with the baseline added."""
    columns = ["year", "group", "cluster", "si"]
    d = pd.concat([frame.assign(group=frame[group])[columns], base[columns]])
    k = d["cluster"].map(k_of).to_numpy()
    c = np.array([cell_index[yg] for yg in zip(d["year"], d["group"])])
    n, e = np.zeros((K, len(cells))), np.zeros((K, len(cells)))
    np.add.at(n, (k, c), 1.0)
    np.add.at(e, (k, c), d["si"].to_numpy(dtype=float))
    return n, e


def cidx(years, groups):
    return [cell_index[(y, g)] for y in years for g in groups]


def rate(e, n, ids):
    d = n[ids].sum()
    return e[ids].sum() / d if d > 0 else np.nan


def stats_from(n, e):
    out = {}
    for label, years in [("recent_pooled", RECENT_YEARS)] + [(y, [y]) for y in RECENT_YEARS]:
        everyone, single, multi = cidx(years, GROUPS), cidx(years, SINGLE), cidx(years, MULTI)
        out[f"{label}|n_any"] = n[everyone].sum()
        out[f"{label}|excluded_share"] = 1 - n[single].sum() / n[everyone].sum()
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
        everyone, single = cidx([y], GROUPS), cidx([y], SINGLE)
        out[f"decomp|{y}|period"] = rate(e, n, single) - rate(e, n, b)
        out[f"decomp|{y}|composition"] = rate(e, n, everyone) - rate(e, n, single)
        out[f"decomp|{y}|total"] = rate(e, n, everyone) - rate(e, n, b)
    return out


def interval(d):
    d = d[np.isfinite(d)]
    return (float(np.quantile(d, 0.025)), float(np.quantile(d, 0.975)), len(d)) if len(d) else (np.nan, np.nan, 0)


# Both rules use the same drawn schools in each replicate, so their differences are paired.
rules = {"A_current": totals(raw, "group_A"), "B_something_else_not_a_race": totals(raw, "group_B")}
points = {r: stats_from(n.sum(axis=0), e.sum(axis=0)) for r, (n, e) in rules.items()}
draws = {r: {k: np.empty(N_BOOT) for k in points[r]} for r in rules}
rng = np.random.default_rng(SEED)
for b in range(N_BOOT):
    drawn = rng.choice(np.arange(K), size=K, replace=True)
    for r, (n, e) in rules.items():
        for k, v in stats_from(n[drawn].sum(axis=0), e[drawn].sum(axis=0)).items():
            draws[r][k][b] = v

# Rule A is the paper's rule, so the rebuilt records have to give the paper's main estimates and
# intervals again. If they don't, the raw files or the harmonization differ, and the script stops.
main = pd.read_csv(MAIN).set_index("estimate")
for k in points["A_current"]:
    if k in main.index:
        lower, upper, _ = interval(draws["A_current"][k])
        if not np.allclose([points["A_current"][k], lower, upper],
                           main.loc[k, ["point", "lower_95", "upper_95"]].to_numpy(dtype=float), rtol=1e-9, atol=1e-9):
            raise SystemExit(f"STOP: the rebuilt records don't reproduce the main estimate {k}")

A, B = "A_current", "B_something_else_not_a_race"
rows = []
for k in points[A]:
    for rule, point, d in [(A, points[A][k], draws[A][k]), (B, points[B][k], draws[B][k]),
                           ("B_minus_A", points[B][k] - points[A][k], draws[B][k] - draws[A][k])]:
        lower, upper, valid = interval(d)
        rows.append({"estimate": k, "rule": rule, "point": float(point), "lower_95": lower, "upper_95": upper,
                     "valid_draws": valid})

# ---------------------------------------------------------------- records excluded only because of "Something else"
# Pooled over the four years, because some yearly counts are under 11. Counts under 11 are left
# out to protect students' privacy.
raw["moves"] = raw["group_A"].isin(MULTI) & raw["group_B"].isin(SINGLE)
# Records that marked both AIAN and NHPI are in the AIAN rows only, so the two sets don't overlap.
counts = []
for ident, d in [("AIAN", raw[raw["aian"]]), ("NHPI", raw[~raw["aian"]]), ("either", raw)]:
    moved = d[d["moves"]]
    excluded = int(d["group_A"].isin(MULTI).sum())
    for label, m in [("any", moved), ("Hispanic or Latinx marked", moved[moved["hisp"]]), ("not marked", moved[~moved["hisp"]])]:
        counts.append({"years": "recent_pooled", "identification": ident, "hispanic_latinx": label,
                       "n_excluded_only_by_something_else": len(m), "events": int(m["si"].sum()),
                       "prevalence": m["si"].mean(), "share_of_excluded_records": len(m) / excluded,
                       "excluded_records": excluded})

# ---------------------------------------------------------------- write the outputs
OUT.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(OUT / "rule_estimates.csv", index=False)
pd.DataFrame(counts).to_csv(OUT / "something_else_counts.csv", index=False)
print(f"Wrote {len(rows)} estimate rows and {len(counts)} count rows to {OUT}")
