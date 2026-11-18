# Reproducing data in "Association between transcranial direct current stimulation and disability and quality of life in individuals with Parkinsonism: cross-sectional study" with a random number generator

**Summary**

- All **688** data cells of the paper's supplementary workbook `Table_1.xlsx` (51 rows: 25 "tDCS", then 26 "non-tDCS"; 14 data columns) are reproduced by one seed-42 stream of NumPy's legacy generator: 586 continuous cells (`np.random.normal(mean, sd, n)`, equal to 16 significant digits) and 102 binary cells (a uniform draw below a threshold).
- The 23 `(mean, sd)` pairs used as generator parameters are exactly the "mean ± SD" values printed in the paper's Table 1, and the columns follow the order of that table. The workbook's own means and SDs equal none of the 46 printed values.
- The paper presents the workbook as the study's data and never mentions simulation.
- The workbook's gender and comorbidity counts differ from Table 1 in all four groups, and none of the 11 printed Table 1 p-values matches a recomputation.

## Paper

Reddy R. S., Tedla J. S., Ahmad I., Kakaraparthi V. N., Dixit S., Gular K., Samuel P. S., Aljehani S. M., Alarabi F. A.
"Association between transcranial direct current stimulation and disability and quality of life in individuals with Parkinsonism: cross-sectional study."
*Frontiers in Neurology* 2025; 16: 1601778, published 21 May 2025.
[doi:10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12133549).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The only data file is the supplementary workbook `Table_1.xlsx` (one sheet, `Sheet1`, transcribed in `PMC12133549-tdcs-parkinsonism.csv` with the workbook's own column names). Rows 2-26 are labelled `tDCS`, rows 27-52 `non-tDCS`; the tDCS-frequency column is empty for the latter. The article only links it.

What the paper says the values are:

- Methods 2.1: "In this cross-sectional analytical study, data on the use of tDCS and its corresponding clinical outcomes were gathered concurrently from August 2023 to May 2024 at the Neurology Department of King Khalid University clinics."
- Results: "Table 1 presents the demographic and clinical characteristics of participants in the tDCS and non-tDCS groups." Table 1 gives "mean ± SD" for each group.
- Data availability statement: "The datasets presented in this study can be found in online repositories." 
- The article text contains none of the words simulated, synthetic, seed, hypothetical, illustrative or example; "random" appears only in "non-randomized".

## Finding

One program, seeded once, draws the columns in sheet order, group 1 and then group 2 (shown for group 1):

```python
import numpy as np
np.random.seed(42)

# tDCS group, n = 25; parameters are Table 1's "tDCS Group" mean and SD
age      = np.random.normal(67.12, 5.98, 25)
male     = np.random.random_sample(25) < 0.56      # Gender (Male=1, Female=0)
bmi      = np.random.normal(24.18, 2.98, 25)
duration = np.random.normal(5.12, 1.76, 25)
stage    = np.random.normal(2.85, 0.75, 25)         # Stage of Parkinsonism (H&Y)
mmse     = np.random.normal(27.45, 2.12, 25)        # "Cognitive Function (MMSE)" (Table 1: MoCA)
psqi     = np.random.normal(6.85, 1.23, 25)
fss      = np.random.normal(3.45, 0.67, 25)
tdcs     = np.random.normal(10.18, 2.45, 25)        # tDCS Frequency (sessions): this group only
pt       = np.random.normal(5.08, 1.02, 25)
comorb   = np.random.random_sample(25) < 0.36      # Presence of Comorbidities (Yes=1, No=0)
adher    = np.random.normal(81.15, 5.12, 25)
pdq39    = np.random.normal(33.85, 6.10, 25)
whodas   = np.random.normal(40.18, 7.98, 25)
# non-tDCS group, n = 26: the same columns with Table 1's "Non-tDCS Group" parameters,
# no tDCS-frequency draw; proportions 0.50 (gender) and 0.4231 (comorbidities)
```

- **Distributions.** Every continuous column is a normal draw whose mean and SD are the printed Table 1 values. The workbook keeps 16 significant digits; `replay.py` counts a cell as reproduced when it equals the generated value rounded to 16 significant digits.
- **Stream positions.** One stream, no gaps: the 14 tDCS-group columns, then the 13 non-tDCS columns, in sheet order.
- **Binary columns.** Each is a uniform draw compared with a threshold. The cells fix the threshold only to an interval (`checks.py` section 8, e.g. (0.5467, 0.5979] for tDCS gender); the replay uses the printed Table 1 proportions, which lie inside every interval.
- **Derived columns.** None; every cell is a direct draw, unrounded. The paper does not say the values were simulated.

How to run: `python replay.py` regenerates all cells, writes `compare.csv` and prints, as its last line:

```
688 of 688 data cells reproduced (published == generated, 16 significant digits).
```

## Published vs generated values

First three and last rows of each group, seven of 14 columns, to four decimals (`compare.csv` has all columns and digits; the two agree to 16 significant digits).

<table>
<tr><th rowspan="2">PatientID</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">Surgery_duration_min</th><th colspan="2">Coronal_dev_mm</th><th colspan="2">ISQ_baseline</th><th colspan="2">ISQ_3mo</th><th colspan="2">Marginal_bone_loss_12mo</th><th colspan="2">Overall_satisfaction</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>Freehand</td><td>59.97</td><td>59.97</td><td>76</td><td>76</td><td>2.11</td><td>2.11</td><td>64.23</td><td>64.23</td><td>71.11</td><td>71.11</td><td>1.83</td><td>1.83</td><td>8.0</td><td>8.0</td></tr>
<tr><td>2</td><td>Freehand</td><td>53.62</td><td>53.62</td><td>83</td><td>83</td><td>1.69</td><td>1.69</td><td>56.16</td><td>56.16</td><td>73.14</td><td>73.14</td><td>1.83</td><td>1.83</td><td>7.5</td><td>7.5</td></tr>
<tr><td>30</td><td>Freehand</td><td>52.08</td><td>52.08</td><td>81</td><td>81</td><td>2.25</td><td>2.25</td><td>57.37</td><td>57.37</td><td>72.88</td><td>72.88</td><td>2.96</td><td>2.96</td><td>8.6</td><td>8.6</td></tr>
<tr><td>31</td><td>Pilot-drilled</td><td>48.98</td><td>48.98</td><td>68</td><td>68</td><td>0.75</td><td>0.75</td><td>59.31</td><td>59.31</td><td>76.61</td><td>76.61</td><td>1.39</td><td>1.39</td><td>8.6</td><td>8.6</td></tr>
<tr><td>60</td><td>Pilot-drilled</td><td>64.76</td><td>64.76</td><td>63</td><td>63</td><td>1.47</td><td>1.47</td><td>65.48</td><td>65.48</td><td>79.1</td><td>79.10</td><td>1.92</td><td>1.92</td><td>10.0</td><td>10.0</td></tr>
<tr><td>62</td><td>Fully guided</td><td>53.14</td><td>53.14</td><td>47</td><td>47</td><td>0.73</td><td>0.73</td><td>57.66</td><td>57.66</td><td>75.6</td><td>75.60</td><td>0.91</td><td>0.91</td><td>8.2</td><td>8.2</td></tr>
<tr><td>90</td><td>Fully guided</td><td>60.13</td><td>60.13</td><td>55</td><td>55</td><td>0.43</td><td>0.43</td><td>59.42</td><td>59.42</td><td>76.64</td><td>76.64</td><td>0.76</td><td>0.76</td><td>9.2</td><td>9.2</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. **Printed means and SDs are not the workbook's.** 0 of 46 printed Table 1 means and SDs equal the workbook's own group value to two decimals (tDCS age: printed 67.12 ± 5.98, workbook 66.14 ± 5.72).
2. **Counts differ.** Workbook counts vs Table 1: male 13 of 25 vs 14 and 10 of 26 vs 13; comorbidities 10 of 25 vs 9 and 10 of 26 vs 11.
3. **Printed p-values.** For the 11 variables with a p-value, none equals the p-value recomputed from the workbook (two-sample t-test) or from the printed means, SDs and group sizes (25 and 26), to three decimals. Example (printed / workbook / from printed): quality of life 0.213 / 0.002 / 0.006.
4. **Values against the stated criteria.** Three H&Y stage values lie outside 1-4 (range 0.86-4.47) and all 51 are non-integer; the "MMSE" column has 6 values above 30 (range 19.93-33.60); one physical-therapy frequency is below the stated minimum of 3 sessions/week. The 25 tDCS session counts are all non-integer (7.83-14.50), whereas Methods say sessions were "thrice weekly over 4 weeks, totaling 20 sessions" and Results say "All 25 participants in the tDCS group completed the scheduled sessions".
5. **Table 2 and the Abstract.** They give disability 42.50 ± 8.12 and 45.30 ± 9.21, whereas Table 1 gives 40.18 ± 7.98 and 43.15 ± 8.32 for the same groups (quality of life 35.10/40.15 vs 33.85/39.21). Table 2's printed t and p are not reproduced from its own means, SDs and group sizes (disability, age < 65: printed p = 0.023, recomputed 0.254). The workbook has 11 and 6 participants under 65 (paper: 18 and 14).
6. **Correlations.** Printed r with tDCS frequency vs the workbook's (tDCS rows, n = 25): disability −0.60 vs +0.34; quality of life −0.43 vs +0.18; physical-therapy frequency +0.38 vs +0.27; medication adherence +0.42 vs −0.17. A printed r of −0.60 at n = 25 implies p = 0.0015, not the printed 0.04. The workbook has no daily-step-count column.
7. **Table 3.** A standardized regression of disability on the five predictors (tDCS rows) gives a tDCS-frequency coefficient of +0.42 (p = 0.100), against the printed −0.28 (p = 0.011); Table 3 names no outcome or sample, so this is one reading.
8. **Stream fact.** The first tDCS BMI cell is the cached second number of the polar-method pair begun by the last Age draw (Technical notes).

## Not explained

- **Binary thresholds.** Only intervals are determined; any threshold inside gives the same cells.
- **Tables 2 and 3, the correlations and Figures 1-2.** They do not follow from the workbook (observations 5-7) and may come from a different dataset.
- **Why Table 1's counts and p-values differ from the workbook.** The workbook may not be the dataset behind Table 1.
- **Labels.** Table 1 and the Methods say MoCA; the workbook column is labelled "MMSE".

## Open checks

- No earlier version (thesis, preprint, conference paper) was searched for; nothing was downloaded beyond the PMC Open Access workbook.
- Whether the authors hold a different file, and what Table 1's figures were computed from, is a question for them.

## Technical notes

- `np.random.seed(42)` is the legacy MT19937 `RandomState`. Its `normal` uses the polar method: normals come in pairs and the second is kept for the next call. A column of 25 normals leaves one cached value, which becomes the next normal column's first cell (observation 8). `random_sample` uses two 32-bit words per value and leaves the cache alone.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

Ravi Shankar Reddy (first author here; King Khalid University in each) wrote other flagged papers.

- [J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis B. A. et al., *J Orthop Surg Res* 2025; 20: 169, [doi:10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y). Shared author: Ravi Shankar Reddy. Its workbook is likewise reproduced by NumPy normal draws with the printed mean ± SD as parameters.
- [J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani T. A. et al., *J Orthop Surg Res* 2025; 20: 644, [doi:10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x). Shared author: Ravi Shankar Reddy. Same seed (42), same kind of recipe, including binary columns drawn below the printed rate.
- Related flagged paper (no reproduction repo yet): Reddy R. S. et al., *Front Public Health* 2024; 12: 1415882, doi:10.3389/fpubh.2024.1415882; shared authors Ravi Shankar Reddy, Jaya Shanker Tedla, Kumar Gular.
- Related flagged paper (no reproduction repo yet): Reddy R. S. et al., *PeerJ* 2024; 12: e17630, doi:10.7717/peerj.17630; shared authors Ravi Shankar Reddy, Jaya Shanker Tedla, Venkata Nagaraj Kakaraparthi.
- Related flagged paper (no reproduction repo yet): Anand S. et al., *PLOS One* 2025; 20: e0323457, doi:10.1371/journal.pone.0323457; shared authors Irshad Ahmad, Ravi Shankar Reddy.
- Related flagged papers (no reproduction repo yet), shared author Ravi Shankar Reddy: ALMohiza M. A. and Reddy R. S., *J Orthop Surg Res* 2025; 20: 285, doi:10.1186/s13018-025-05683-6; Alkhamis B. A. et al., *PLOS ONE* 2024; 19: e0298625, doi:10.1371/journal.pone.0298625; Alkhamis B. A. et al., *Front Psychiatry* 2025; 16: 1610894, doi:10.3389/fpsyt.2025.1610894; Kardm S. M. et al., *Front Aging Neurosci* 2025; 17: 1615399, doi:10.3389/fnagi.2025.1615399; Koura G. et al., *Front Pediatr* 2025; 13: 1595125, doi:10.3389/fped.2025.1595125; Alshahrani A. et al., *Front Public Health* 2025; 13: 1497079, doi:10.3389/fpubh.2025.1497079; Reddy R. S. et al., *PeerJ* 2025; 13: e20372, doi:10.7717/peerj.20372; Koura G. M. et al., *Front Med* 2026; 13: 1760680, doi:10.3389/fmed.2026.1760680.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Sheet1], column 'Age (years)' | `np.random.seed(42)`, then `np.random.normal(69.45, 6.45, 358)` | — | 332–357 | 26 of 26 |
| F1B2 | Table_1.xlsx [Sheet1], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(25.02, 3.15, 402)` | — | 376–401 | 26 of 26 |
| F1B3 | Table_1.xlsx [Sheet1], column 'Duration of Parkinsonism (years)' | `np.random.seed(42)`, then `np.random.normal(6.32, 1.8, 428)` | — | 402–427 | 26 of 26 |
| F1B4 | Table_1.xlsx [Sheet1], column 'Stage of Parkinsonism (H&Y)' | `np.random.seed(42)`, then `np.random.normal(3.12, 0.83, 454)` | — | 428–453 | 26 of 26 |
| F1B5 | Table_1.xlsx [Sheet1], column 'Cognitive Function (MMSE)' | `np.random.seed(42)`, then `np.random.normal(25.78, 2.54, 480)` | — | 454–479 | 26 of 26 |
| F1B6 | Table_1.xlsx [Sheet1], column 'Sleep Quality (PSQI Score)' | `np.random.seed(42)`, then `np.random.normal(7.42, 1.31, 506)` | — | 480–505 | 26 of 26 |
| F1B7 | Table_1.xlsx [Sheet1], column 'Fatigue Levels (FSS)' | `np.random.seed(42)`, then `np.random.normal(4.12, 0.72, 532)` | — | 506–531 | 26 of 26 |
| F1B8 | Table_1.xlsx [Sheet1], column 'Physical Therapy Frequency (sessions/week)' | `np.random.seed(42)`, then `np.random.normal(5.42, 1.15, 558)` | — | 532–557 | 26 of 26 |
| F1B9 | Table_1.xlsx [Sheet1], column 'Medication Adherence (%)' | `np.random.seed(42)`, then `np.random.normal(76.48, 6.05, 608)` | — | 582–607 | 26 of 26 |
| F1B10 | Table_1.xlsx [Sheet1], column 'Quality of Life Score (PDQ-39)' | `np.random.seed(42)`, then `np.random.normal(39.21, 7.25, 634)` | — | 608–633 | 26 of 26 |
| F1B11 | Table_1.xlsx [Sheet1], column 'Disability Score (WHODAS 2.0)' | `np.random.seed(42)`, then `np.random.normal(43.15, 8.32, 660)` | — | 634–659 | 26 of 26 |
| F1B12 | Table_1.xlsx [Sheet1], column 'Age (years)' | `np.random.seed(42)`, then `np.random.normal(67.12, 5.98, 25)` | — | 0–24 | 25 of 25 |
| F1B13 | Table_1.xlsx [Sheet1], column 'Duration of Parkinsonism (years)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(5.12, 1.76, 87)` | — | 62–86 | 25 of 25 |
| F1B14 | Table_1.xlsx [Sheet1], column 'Stage of Parkinsonism (H&Y)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(2.85, 0.75, 112)` | — | 87–111 | 25 of 25 |
| F1B15 | Table_1.xlsx [Sheet1], column 'Cognitive Function (MMSE)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(27.45, 2.12, 137)` | — | 112–136 | 25 of 25 |
| F1B16 | Table_1.xlsx [Sheet1], column 'Sleep Quality (PSQI Score)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(6.85, 1.23, 162)` | — | 137–161 | 25 of 25 |
| F1B17 | Table_1.xlsx [Sheet1], column 'Fatigue Levels (FSS)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(3.45, 0.67, 187)` | — | 162–186 | 25 of 25 |
| F1B18 | Table_1.xlsx [Sheet1], column 'tDCS Frequency (sessions)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(10.18, 2.45, 212)` | — | 187–211 | 25 of 25 |
| F1B19 | Table_1.xlsx [Sheet1], column 'Physical Therapy Frequency (sessions/week)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(5.08, 1.02, 237)` | — | 212–236 | 25 of 25 |
| F1B20 | Table_1.xlsx [Sheet1], column 'Quality of Life Score (PDQ-39)' | `np.random.seed(42)`, then `np.random.normal(33.85, 6.1, 307)` | — | 282–306 | 25 of 25 |
| F1B21 | Table_1.xlsx [Sheet1], column 'Disability Score (WHODAS 2.0)' | `np.random.seed(42)`, then `np.random.normal(40.18, 7.98, 332)` | — | 307–331 | 25 of 25 |
| F1B22 | Table_1.xlsx [Sheet1], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(24.18, 2.98, 62)` | — | 38–61 | 24 of 24 |
| F1B23 | Table_1.xlsx [Sheet1], column 'Medication Adherence (%)' | `np.random.seed(42)`, then `np.random.normal(81.15, 5.12, 282)` | — | 258–281 | 24 of 24 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC12133549-tdcs-parkinsonism.csv` | the workbook, transcribed |
| `replay.py` | regenerates all 688 cells (NumPy only), writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated, diff per cell |
| `checks.py` | observations 1-8 |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the downloaded workbook; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declare that financial support was received for the research and/or publication of this article. King Salman Center for Disability Research, KSRG-2024-187."
