"""Regenerate every data cell of the supplementary workbook (Table_1.xlsx) of

  Reddy et al. 2025, Front. Neurol. 16:1601778,
  "Association between transcranial direct current stimulation and disability and quality of
   life in individuals with Parkinsonism: cross-sectional study"

from one seed-42 stream of NumPy's legacy generator (np.random.RandomState), using only NumPy.

The recipe (group 1 = 25 tDCS rows, then group 2 = 26 non-tDCS rows, columns in sheet order):
    continuous column: np.random.normal(mean, sd, n), with mean and sd = the "mean +/- SD"
                       printed in the paper's Table 1 for that group
    binary column:     np.random.random_sample(n) < p, with p = the group's printed proportion
    'tDCS Frequency (sessions)' is drawn for the tDCS group only.

The workbook stores 16 significant digits, so a cell counts as reproduced when it equals the
generated value rounded to 16 significant digits (float(format(x, '.16g'))).

Reads PMC12133549-tdcs-parkinsonism.csv, writes compare.csv, prints a summary ending in
'N of N ...' and exits non-zero if any cell does not reproduce.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 42
N_GROUP = (25, 26)
GROUPS = ("tDCS", "non-tDCS")

# (column, kind, tDCS parameter, non-tDCS parameter); parameters are (mean, sd) from Table 1,
# or the proportion p for binary columns. None = column not drawn for that group.
COLUMNS = [
    ("Age (years)", "normal", (67.12, 5.98), (69.45, 6.45)),
    ("Gender (Male=1, Female=0)", "binary", 0.56, 0.50),
    ("BMI (kg/m²)", "normal", (24.18, 2.98), (25.02, 3.15)),
    ("Duration of Parkinsonism (years)", "normal", (5.12, 1.76), (6.32, 1.80)),
    ("Stage of Parkinsonism (H&Y)", "normal", (2.85, 0.75), (3.12, 0.83)),
    ("Cognitive Function (MMSE)", "normal", (27.45, 2.12), (25.78, 2.54)),
    ("Sleep Quality (PSQI Score)", "normal", (6.85, 1.23), (7.42, 1.31)),
    ("Fatigue Levels (FSS)", "normal", (3.45, 0.67), (4.12, 0.72)),
    ("tDCS Frequency (sessions)", "normal", (10.18, 2.45), None),
    ("Physical Therapy Frequency (sessions/week)", "normal", (5.08, 1.02), (5.42, 1.15)),
    ("Presence of Comorbidities (Yes=1, No=0)", "binary", 0.36, 0.4231),
    ("Medication Adherence (%)", "normal", (81.15, 5.12), (76.48, 6.05)),
    ("Quality of Life Score (PDQ-39)", "normal", (33.85, 6.10), (39.21, 7.25)),
    ("Disability Score (WHODAS 2.0)", "normal", (40.18, 7.98), (43.15, 8.32)),
]


def generate():
    """Return {(group_index, column): array}, drawing in the order described above."""
    rs = np.random.RandomState(SEED)
    out = {}
    for g in (0, 1):
        n = N_GROUP[g]
        for name, kind, p_tdcs, p_non in COLUMNS:
            par = (p_tdcs, p_non)[g]
            if par is None:
                continue
            if kind == "normal":
                out[(g, name)] = rs.normal(par[0], par[1], n)
            else:
                out[(g, name)] = (rs.random_sample(n) < par).astype(int)
    return out


def main():
    with open(HERE / "PMC12133549-tdcs-parkinsonism.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != sum(N_GROUP):
        sys.exit(f"expected {sum(N_GROUP)} rows, found {len(rows)}")
    gen = generate()

    header = ["sheet_row", "Group"]
    for name, *_ in COLUMNS:
        header += [f"{name}_published", f"{name}_generated", f"{name}_diff"]
    out_rows, n_ok, n_cells, bad = [], 0, 0, []
    per_col = {}
    for i, row in enumerate(rows):
        g = 0 if i < N_GROUP[0] else 1
        k = i if g == 0 else i - N_GROUP[0]
        if row["Group"] != GROUPS[g]:
            sys.exit(f"row {i + 2}: Group {row['Group']!r}, expected {GROUPS[g]!r}")
        rec = [i + 2, row["Group"]]
        for name, kind, *_ in COLUMNS:
            raw = row[name]
            if (g, name) not in gen:
                if raw != "":
                    bad.append((i + 2, name, raw, "not drawn"))
                rec += ["", "", ""]
                continue
            x = gen[(g, name)][k]
            n_cells += 1
            c = per_col.setdefault(name, [0, 0])
            c[1] += 1
            if kind == "normal":
                pub = float(raw)
                ok = pub == float(format(x, ".16g"))
                d = pub - x
                rec += [raw, repr(float(x)), "0" if d == 0 else f"{d:.2e}"]
            else:
                pub = int(raw)
                ok = pub == int(x)
                rec += [raw, str(int(x)), "0" if ok else str(pub - int(x))]
            if ok:
                n_ok += 1
                c[0] += 1
            else:
                bad.append((i + 2, name, raw, repr(x)))
        out_rows.append(rec)

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(out_rows)

    print(f"np.random.RandomState({SEED}); groups {GROUPS[0]} (n={N_GROUP[0]}), {GROUPS[1]} (n={N_GROUP[1]})")
    for name, (ok, tot) in per_col.items():
        print(f"  {name:45s} {ok:3d} of {tot:3d}")
    for b in bad[:10]:
        print("  MISMATCH", b)
    print(f"{n_ok} of {n_cells} data cells reproduced (published == generated, 16 significant digits).")
    sys.exit(0 if n_ok == n_cells else 1)


if __name__ == "__main__":
    main()
