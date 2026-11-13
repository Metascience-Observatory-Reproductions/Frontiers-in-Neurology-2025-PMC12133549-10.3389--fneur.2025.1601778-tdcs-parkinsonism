"""Consistency checks on the workbook that need no generator, plus two stream facts.

Everything printed here is computed from PMC12133549-tdcs-parkinsonism.csv (the workbook,
transcribed) and from numbers printed in the paper (Tables 1-2 and the Results text), which are
typed in below.  Run:  python checks.py
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
with open(HERE / "PMC12133549-tdcs-parkinsonism.csv", newline="", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))
G = np.array([r["Group"] for r in ROWS])
T, N = G == "tDCS", G == "non-tDCS"


def col(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in ROWS])


def head(s):
    print("\n" + s)
    print("-" * len(s))


# Table 1 as printed: column -> ((tDCS mean, sd), (non-tDCS mean, sd), printed p)
TABLE1 = {
    "Age (years)": ((67.12, 5.98), (69.45, 6.45), 0.241),
    "BMI (kg/m²)": ((24.18, 2.98), (25.02, 3.15), 0.117),
    "Duration of Parkinsonism (years)": ((5.12, 1.76), (6.32, 1.80), 0.032),
    "Stage of Parkinsonism (H&Y)": ((2.85, 0.75), (3.12, 0.83), 0.112),
    "Cognitive Function (MMSE)": ((27.45, 2.12), (25.78, 2.54), 0.045),   # printed as "Cognitive function (MoCA)"
    "Sleep Quality (PSQI Score)": ((6.85, 1.23), (7.42, 1.31), 0.052),
    "Fatigue Levels (FSS)": ((3.45, 0.67), (4.12, 0.72), 0.034),
    "Physical Therapy Frequency (sessions/week)": ((5.08, 1.02), (5.42, 1.15), 0.215),
    "Medication Adherence (%)": ((81.15, 5.12), (76.48, 6.05), 0.001),
    "Quality of Life Score (PDQ-39)": ((33.85, 6.10), (39.21, 7.25), 0.213),
    "Disability Score (WHODAS 2.0)": ((40.18, 7.98), (43.15, 8.32), 0.087),
}

# 1 ------------------------------------------------------------------------------------------
head("1. Printed Table 1 mean ± SD vs the workbook's own group mean and SD")
print(f"{'column':45s} {'group':9s} {'printed':>14s} {'workbook':>14s}  match to 2 dp")
n_match, n_tot = 0, 0
for name, (pt, pn, _) in TABLE1.items():
    x = col(name)
    for lab, pr, m in (("tDCS", pt, T), ("non-tDCS", pn, N)):
        mean, sd = np.mean(x[m]), np.std(x[m], ddof=1)
        ok_m, ok_s = round(mean, 2) == pr[0], round(sd, 2) == pr[1]
        n_tot += 2
        n_match += ok_m + ok_s
        print(f"{name:45s} {lab:9s} {pr[0]:7.2f}±{pr[1]:5.2f} {mean:8.2f}±{sd:5.2f}  mean {ok_m}, SD {ok_s}")
x = col("tDCS Frequency (sessions)")[T]
print(f"{'tDCS Frequency (sessions)':45s} {'tDCS':9s} {10.18:7.2f}±{2.45:5.2f} {x.mean():8.2f}±{x.std(ddof=1):5.2f}  "
      f"mean {round(x.mean(), 2) == 10.18}, SD {round(x.std(ddof=1), 2) == 2.45}")
n_tot += 2
n_match += (round(x.mean(), 2) == 10.18) + (round(x.std(ddof=1), 2) == 2.45)
print(f"=> {n_match} of {n_tot} printed means and SDs equal the workbook's own value to 2 decimals.")

# 2 ------------------------------------------------------------------------------------------
head("2. Binary columns: counts in the workbook vs Table 1")
for name, printed in (("Gender (Male=1, Female=0)", ("14 of 25", "13 of 26")),
                      ("Presence of Comorbidities (Yes=1, No=0)", ("9 of 25", "11 of 26"))):
    x = col(name)
    print(f"{name:42s} workbook tDCS {int(x[T].sum())} of {T.sum()}, non-tDCS {int(x[N].sum())} of {N.sum()}"
          f"   | Table 1: {printed[0]}, {printed[1]}")

# 3 ------------------------------------------------------------------------------------------
head("3. Table 1 p-values: printed vs recomputed from the printed mean ± SD vs from the workbook")
print(f"{'column':45s} {'printed':>8s} {'from printed':>13s} {'from workbook':>14s}")
n_pr = n_wb = 0
for name, (pt, pn, p) in TABLE1.items():
    p_pr = stats.ttest_ind_from_stats(pt[0], pt[1], 25, pn[0], pn[1], 26, equal_var=True).pvalue
    x = col(name)
    p_wb = stats.ttest_ind(x[T], x[N], equal_var=True).pvalue
    n_pr += abs(p_pr - p) < 0.0005
    n_wb += abs(p_wb - p) < 0.0005
    print(f"{name:45s} {p:8.3f} {p_pr:13.3f} {p_wb:14.3f}")
print(f"=> printed p equals the recomputed p to 3 decimals: from the printed mean ± SD {n_pr} of {len(TABLE1)}, from the workbook {n_wb} of {len(TABLE1)}")
print("(pooled-variance t-test; Welch gives nearly identical values)")

# 4 ------------------------------------------------------------------------------------------
head("4. Workbook values against the study's stated inclusion criteria and scale limits")
age, hy, mmse = col("Age (years)"), col("Stage of Parkinsonism (H&Y)"), col("Cognitive Function (MMSE)")
dur, pt_f, ses = col("Duration of Parkinsonism (years)"), col("Physical Therapy Frequency (sessions/week)"), col("tDCS Frequency (sessions)")
print(f"Age, inclusion 40-80: range {age.min():.2f}-{age.max():.2f}; outside 40-80: {int(((age < 40) | (age > 80)).sum())}")
print(f"H&Y stage, inclusion 1-4: range {hy.min():.2f}-{hy.max():.2f}; outside 1-4: {int(((hy < 1) | (hy > 4)).sum())}; "
      f"non-integer values: {int((hy != np.round(hy)).sum())} of {len(hy)}")
print(f"Duration, inclusion >= 1 year: min {dur.min():.2f}; below 1: {int((dur < 1).sum())}")
print(f"PT sessions/week, inclusion >= 3: min {pt_f.min():.2f}; below 3: {int((pt_f < 3).sum())} of {len(pt_f)}")
print(f"'MMSE' column: range {mmse.min():.2f}-{mmse.max():.2f}; above 30 (the scale maximum): {int((mmse > 30).sum())}; "
      f"non-integer: {int((mmse != np.round(mmse)).sum())} of {len(mmse)}")
print(f"Exclusion MoCA < 26 (the paper's score; the workbook column is labelled MMSE): values below 26: "
      f"{int((mmse < 26).sum())} of {len(mmse)}")
s = ses[T]
print(f"tDCS sessions (tDCS group): range {s.min():.2f}-{s.max():.2f}; non-integer: {int((s != np.round(s)).sum())} of {len(s)}; "
      f"protocol in Methods: 20 sessions")
for name in ("Sleep Quality (PSQI Score)", "Fatigue Levels (FSS)"):
    x = col(name)
    print(f"{name}: range {x.min():.2f}-{x.max():.2f}; non-integer {int((x != np.round(x)).sum())} of {len(x)}")

# 5 ------------------------------------------------------------------------------------------
head("5. Table 2 and Abstract vs Table 1 and the workbook")
who, pdq = col("Disability Score (WHODAS 2.0)"), col("Quality of Life Score (PDQ-39)")
print("                       Table 1 (printed)   Table 2 / Abstract (printed)   workbook")
print(f"WHODAS tDCS            40.18 ± 7.98        42.50 ± 8.12                  {who[T].mean():.2f} ± {who[T].std(ddof=1):.2f}")
print(f"WHODAS non-tDCS        43.15 ± 8.32        45.30 ± 9.21                  {who[N].mean():.2f} ± {who[N].std(ddof=1):.2f}")
print(f"PDQ-39 tDCS            33.85 ± 6.10        35.10 ± 6.45                  {pdq[T].mean():.2f} ± {pdq[T].std(ddof=1):.2f}")
print(f"PDQ-39 non-tDCS        39.21 ± 7.25        40.15 ± 7.32                  {pdq[N].mean():.2f} ± {pdq[N].std(ddof=1):.2f}")
r = stats.ttest_ind_from_stats(42.50, 8.12, 25, 45.30, 9.21, 26)
print(f"Table 2 WHODAS: printed t = -0.21, p = 0.131; from the printed means/SDs with n = 25/26: t = {r.statistic:.2f}, p = {r.pvalue:.3f}")
r = stats.ttest_ind_from_stats(35.10, 6.45, 25, 40.15, 7.32, 26)
print(f"Table 2 PDQ-39: printed t = -1.97, p = 0.236; from the printed means/SDs with n = 25/26: t = {r.statistic:.2f}, p = {r.pvalue:.3f}")
r = stats.ttest_ind_from_stats(40.20, 7.85, 18, 43.50, 8.10, 14)
print(f"Table 2 WHODAS age<65 (n=18/14): printed t = -1.29, p = 0.023; from the printed means/SDs: t = {r.statistic:.2f}, p = {r.pvalue:.3f}")
r = stats.ttest_ind_from_stats(30.50, 5.85, 12, 34.20, 6.50, 10)
print(f"Table 2 PDQ-39 H&Y 1-2 (n=12/10): printed t = -2.19, p = 0.004; from the printed means/SDs: t = {r.statistic:.2f}, p = {r.pvalue:.3f}")
print(f"Subgroup sizes in the workbook: age < 65: tDCS {int((age[T] < 65).sum())}, non-tDCS {int((age[N] < 65).sum())} (paper: 18 / 14); "
      f"H&Y <= 2 (stage rounded): tDCS {int((np.round(hy[T]) <= 2).sum())}, non-tDCS {int((np.round(hy[N]) <= 2).sum())} (paper: 12 / 10)")

# 6 ------------------------------------------------------------------------------------------
head("6. Correlations with tDCS frequency (Results text) vs workbook (tDCS group, n = 25)")
adh = col("Medication Adherence (%)")
for lab, y, rp, pp in (("WHODAS 2.0", who, -0.60, 0.04), ("PDQ-39", pdq, -0.43, 0.039),
                       ("PT sessions/week", pt_f, 0.38, 0.047), ("medication adherence", adh, 0.42, 0.035)):
    r, p = stats.pearsonr(ses[T], y[T])
    t = rp * np.sqrt(23 / (1 - rp ** 2))
    p_impl = 2 * stats.t.sf(abs(t), 23)
    print(f"tDCS freq vs {lab:22s} printed r = {rp:+.2f}, p = {pp:.3f} (p implied by that r at n = 25: {p_impl:.4f}); workbook r = {r:+.2f}, p = {p:.3f}")
print("The workbook has no 'daily step count' column (the text reports r = 0.36, p = 0.049 for it).")

# 7 ------------------------------------------------------------------------------------------
head("7. Table 3 standardized regression of WHODAS on tDCS frequency, age, gender, H&Y, PT frequency (tDCS rows, n = 25)")
X = np.column_stack([ses[T], age[T], col("Gender (Male=1, Female=0)")[T], hy[T], pt_f[T]])
y = who[T]
Z = (X - X.mean(0)) / X.std(0, ddof=1)
zy = (y - y.mean()) / y.std(ddof=1)
A = np.column_stack([np.ones(len(zy)), Z])
beta, *_ = np.linalg.lstsq(A, zy, rcond=None)
res = zy - A @ beta
df = len(zy) - A.shape[1]
se = np.sqrt(np.diag(np.linalg.inv(A.T @ A)) * (res @ res) / df)
p = 2 * stats.t.sf(np.abs(beta / se), df)
printed = [(-0.28, 0.011), (0.26, 0.046), (0.05, 0.04), (0.36, 0.046), (-0.10, 0.038)]
for lab, b, s_, pv, (bp, pp) in zip(("tDCS frequency", "Age", "Gender", "H&Y stage", "PT frequency"), beta[1:], se[1:], p[1:], printed):
    print(f"{lab:15s} printed beta {bp:+.2f} (p {pp:.3f}); workbook beta {b:+.2f}, SE {s_:.2f}, p {pv:.3f}")
print("(Table 3 does not state the outcome or the sample; the WHODAS outcome in the tDCS rows is the reading the Results text suggests.)")

# 8 ------------------------------------------------------------------------------------------
head("8. Stream facts (NumPy only; the binary columns are uniform draws compared with a threshold)")
rs = np.random.RandomState(42)
z = rs.standard_normal(26)
first_bmi = col("BMI (kg/m²)")[0]
print(f"Age (tDCS): 25 normals leave the 26th polar-method normal cached; the first tDCS BMI cell is that cached value: "
      f"{24.18 + 2.98 * z[25]:.14f} vs workbook {first_bmi:.14f}")
print("So the first BMI cell is not a fresh draw: it is the second number of the pair whose first number was the last Age draw.")
import replay  # the recipe: same directory, NumPy only

rs = np.random.RandomState(replay.SEED)
for g, lab in enumerate(replay.GROUPS):
    n = replay.N_GROUP[g]
    for name, kind, p_t, p_n in replay.COLUMNS:
        par = (p_t, p_n)[g]
        if par is None:
            continue
        if kind == "normal":
            rs.normal(par[0], par[1], n)
            continue
        u = rs.random_sample(n)
        v = col(name)[T if g == 0 else N]
        lo, hi = u[v == 1].max(), u[v == 0].min()
        print(f"{name:42s} {lab:9s} every 1 has u < {lo:.4f}, every 0 has u >= {hi:.4f}: any threshold p in "
              f"({lo:.4f}, {hi:.4f}] gives the same column; p used in replay.py = {par}")
