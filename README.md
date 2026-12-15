# Reproducing data in "Genetic algorithm-based coverage path planning for autonomous aircraft cabin cleaning by reconfigurable robot" with a random number generator

**Summary**

- All **1,800 per-run values** in the S1 files `Table12dataset.csv` (path length) and
  `Table13dataset.csv` (energy consumption) are reproduced exactly, to the 2 printed decimals.
- Recipe: NumPy's legacy generator, `np.random.seed(2024)` for path length and
  `np.random.seed(2025)` for energy; for each seat count and algorithm in file order,
  `np.round(np.random.normal(m, f * m, 30), 2)`, where `m` is the value printed in Table 12 or 13
  and `f` is 0.04 (path) or 0.05 (energy).
- The paper presents the files as the data behind Tables 12 and 13, and each table value as "the
  average performance over 30 multiple independent runs with different random initializations"
  of the GA, ACO, DE, PSO and Greedy Search planners. It does not say the runs were generated.
- The printed table values are the centres of the normal draws: the 30-run means in the files
  round to them in 5 of 30 path cells and 2 of 30 energy cells. Greedy Search, described as
  deterministic, varies from run to run like the other planners.

**Paper.** Dinh C. H., Qi C. Y., Van H. V., Chen G., Mohan R. E., Le A. V. "Genetic
algorithm-based coverage path planning for autonomous aircraft cabin cleaning by reconfigurable
robot." *PLOS One* 2026; 21(5): e0349395.
[doi:10.1371/journal.pone.0349395](https://doi.org/10.1371/journal.pone.0349395) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13218528).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1371/journal.pone.0349395](https://doi.org/10.1371/journal.pone.0349395) and download
   Supporting Information "S1 File. Dataset for Tables." (`pone.0349395.s001.zip`). Unzip it. The
   values are in `Table12dataset.csv`, column `Path Length (m)`, rows 2-901, and
   `Table13dataset.csv`, column `Energy Consumption (Wh)`, rows 2-901 (30 trials for each of 6 seat
   counts × 5 algorithms). `s1_table12.csv` and `s1_table13.csv` in this repository are these two
   files, unchanged; Tables 12 and 13 of the article are transcribed in `paper_tables_12_13.csv`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2026-PMC13218528-10.1371--journal.pone.0349395-path-planning-benchmarks.git
   cd PLOS-One-2026-PMC13218528-10.1371--journal.pone.0349395-path-planning-benchmarks
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed` / `np.random.normal`), whose
   stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table12dataset.csv, Path Length (m), seed 2024, sd = 4% of the Table 12 value: 900 of 900 reproduced
   Table13dataset.csv, Energy Consumption (Wh), seed 2025, sd = 5% of the Table 13 value: 900 of 900 reproduced
   both files rebuilt byte for byte from the rounded draws: True
   1800 of 1800 published values reproduced exactly (2 decimals); compare.csv written.
   ```
   Success is the last line `1800 of 1800 ...` and exit status 0. It writes `compare.csv` with the
   published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(2024)
   print(np.round(np.random.normal(15.2, 0.04 * 15.2, 30), 2)[:4])   # 10 seats, GA, path length
   np.random.seed(2025)
   print(np.round(np.random.normal(76.3, 0.05 * 76.3, 30), 2)[:4])   # 10 seats, GA, energy
   ```
   prints
   ```
   [16.21 15.65 15.08 15.11]
   [75.95 79.1  70.81 73.77]
   ```
   These equal the first four rows (10 seats, GA, trials 1-4) of `Table12dataset.csv`, column
   `Path Length (m)`: 16.21, 15.65, 15.08, 15.11; and of `Table13dataset.csv`, column
   `Energy Consumption (Wh)`: 75.95, 79.1, 70.81, 73.77. 15.2 and 76.3 are the GA values for 10
   seats printed in Tables 12 and 13.

## Dataset

Section 4.6 ("Results for process C using GA TSP optimization-based algorithms") compares the
proposed GA with Ant Colony Optimization, Differential Evolution, Particle Swarm Optimization and
a Greedy Search for visiting 10 to 100 target seats. Table 12 is captioned "Comparison of Total
Path Length (m) for Different Algorithms with Varying Numbers of Target Seats" and Table 13
"Comparison of Estimated Energy Consumption (Wh) for Different Algorithms with Varying Numbers of
Target Seats".

What the paper says about the values (Section 4.6):

- "All methods were evaluated under identical experimental conditions, including the same cabin
  layouts, waypoint sets, cost functions, and termination criteria".
- "Each reported result represents the average performance over 30 multiple independent runs
  with different random initializations, which helps mitigate stochastic bias."
- "Greedy Search: Sequential nearest-neighbor selection, operating deterministically without
  stochastic optimization."
- "The numerical results in Table 12 demonstrate the outperform of the proposed GA-based
  optimization approach in total path length across all tested waypoint configurations".
- "Note that energy values are computed using the total cost function T C as in Eq 8".

The supporting information is listed as "S1 File. Dataset for Tables." The data availability
statement reads "All relevant data are within the manuscript and its Supporting Information
files." The simulations are described as run in "a custom simulation environment developed in
Python and ROS environment" (Section 4.4.1).

The S1 zip has five files, one per table: `Table9dataset.csv` to `Table13dataset.csv`. The screen
read only Tables 12 and 13; the other three are covered under "Not explained".

## Finding

```python
import numpy as np

SEATS = [10, 20, 30, 40, 50, 100]
ALGORITHMS = ["GA", "ACO", "DE", "PSO", "Greedy"]

# Table 12, total path length (m): one row per seat count, columns GA, ACO, DE, PSO, Greedy Search
TABLE_12 = {10: [15.2, 16.8, 17.1, 16.5, 18.0], 20: [28.4, 30.1, 31.3, 29.5, 32.0],
            30: [41.6, 44.2, 45.0, 43.1, 46.5], 40: [54.8, 58.5, 59.7, 56.2, 61.0],
            50: [67.9, 72.3, 73.8, 69.7, 75.5], 100: [131.4, 140.6, 144.2, 136.8, 148.9]}

# Table 13, estimated energy consumption (Wh), same layout
TABLE_13 = {10: [76.3, 84.7, 86.4, 83.6, 90.8], 20: [142.5, 151.9, 157.6, 148.3, 160.4],
            30: [208.2, 221.6, 225.9, 216.7, 233.5], 40: [274.8, 293.4, 299.2, 281.5, 305.9],
            50: [340.6, 362.8, 369.3, 349.7, 378.4], 100: [667.1, 704.5, 721.3, 689.8, 742.6]}

# Table12dataset.csv: 30 trials per seat count and algorithm, sd = 4% of the table value
np.random.seed(2024)
with open("Table12dataset.csv", "w") as f:
    f.write("Target Seats,Algorithm,Trial,Path Length (m)\n")
    for seats in SEATS:
        for algorithm, mean in zip(ALGORITHMS, TABLE_12[seats]):
            runs = np.round(np.random.normal(mean, 0.04 * mean, 30), 2)
            for trial in range(30):
                f.write(f"{seats},{algorithm},{trial + 1},{runs[trial]}\n")

# Table13dataset.csv: the same layout, sd = 5% of the table value
np.random.seed(2025)
with open("Table13dataset.csv", "w") as f:
    f.write("Target Seats,Algorithm,Trial,Energy Consumption (Wh)\n")
    for seats in SEATS:
        for algorithm, mean in zip(ALGORITHMS, TABLE_13[seats]):
            runs = np.round(np.random.normal(mean, 0.05 * mean, 30), 2)
            for trial in range(30):
                f.write(f"{seats},{algorithm},{trial + 1},{runs[trial]}\n")
```

This program writes both files exactly as published, byte for byte, including the way each
number is printed (`79.1`, not `79.10`); `replay.py` checks this too.

- **Distributions.** Each of the 60 cells (6 seat counts × 5 algorithms × 2 files) is 30 draws
  from a normal distribution centred on the value printed in Table 12 or 13, with a standard
  deviation of 4% (path length) or 5% (energy) of that value, rounded to 2 decimals.
- **Stream positions.** One seed per file, drawn once, in file order: seat count 10 to 100, and
  within each seat count GA, ACO, DE, PSO, Greedy. Each file uses draws 0-899 of its seed with
  no gaps.
- **No derived columns.** Energy is not computed from path length: the two files use separate
  seeds, and path and energy of the same run are uncorrelated (observation 4).
- The paper does not say the per-run values were simulated or generated.

Run and check it as described under "How to reproduce".

## Published vs generated values

First, second and last trial of five of the 60 blocks; the generated value is rounded to 2
decimals as printed. `compare.csv` has all 900 rows, with the unrounded generated values.

<table>
<tr><th rowspan="2">S1 row</th><th rowspan="2">Target Seats</th><th rowspan="2">Algorithm</th><th rowspan="2">Trial</th><th colspan="2">Path Length (m)</th><th colspan="2">Energy Consumption (Wh)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>10</td><td>GA</td><td>1</td><td>16.21</td><td>16.21</td><td>75.95</td><td>75.95</td></tr>
<tr><td>3</td><td>10</td><td>GA</td><td>2</td><td>15.65</td><td>15.65</td><td>79.1</td><td>79.10</td></tr>
<tr><td>31</td><td>10</td><td>GA</td><td>30</td><td>15.59</td><td>15.59</td><td>76.06</td><td>76.06</td></tr>
<tr><td>122</td><td>10</td><td>Greedy</td><td>1</td><td>18.08</td><td>18.08</td><td>93.81</td><td>93.81</td></tr>
<tr><td>123</td><td>10</td><td>Greedy</td><td>2</td><td>19.36</td><td>19.36</td><td>86.93</td><td>86.93</td></tr>
<tr><td>151</td><td>10</td><td>Greedy</td><td>30</td><td>17.96</td><td>17.96</td><td>82.51</td><td>82.51</td></tr>
<tr><td>692</td><td>50</td><td>PSO</td><td>1</td><td>69.56</td><td>69.56</td><td>332.05</td><td>332.05</td></tr>
<tr><td>693</td><td>50</td><td>PSO</td><td>2</td><td>70.82</td><td>70.82</td><td>339.95</td><td>339.95</td></tr>
<tr><td>721</td><td>50</td><td>PSO</td><td>30</td><td>70.71</td><td>70.71</td><td>325.29</td><td>325.29</td></tr>
<tr><td>752</td><td>100</td><td>GA</td><td>1</td><td>129.6</td><td>129.60</td><td>621.38</td><td>621.38</td></tr>
<tr><td>753</td><td>100</td><td>GA</td><td>2</td><td>135.92</td><td>135.92</td><td>636.05</td><td>636.05</td></tr>
<tr><td>781</td><td>100</td><td>GA</td><td>30</td><td>126.48</td><td>126.48</td><td>681.21</td><td>681.21</td></tr>
<tr><td>872</td><td>100</td><td>Greedy</td><td>1</td><td>151.56</td><td>151.56</td><td>692.19</td><td>692.19</td></tr>
<tr><td>873</td><td>100</td><td>Greedy</td><td>2</td><td>149.64</td><td>149.64</td><td>684.44</td><td>684.44</td></tr>
<tr><td>901</td><td>100</td><td>Greedy</td><td>30</td><td>156.27</td><td>156.27</td><td>775.71</td><td>775.71</td></tr>
</table>

## Blocks by seed

Two seeds of NumPy's legacy generator, one per file (table from `python blocks_by_seed.py`):

| seed | generator | file, column | blocks | cells | draws used | S1 rows |
|---|---|---|---|---|---|---|
| 2024 | NumPy legacy `normal`, sd = 4% of the table value | `Table12dataset.csv`, `Path Length (m)` | 30 | 900 | 0-899 | 2-901 |
| 2025 | NumPy legacy `normal`, sd = 5% of the table value | `Table13dataset.csv`, `Energy Consumption (Wh)` | 30 | 900 | 0-899 | 2-901 |
| **total** | | | **60** | **1800** | | |

The two seeds are consecutive integers. Within each file the 30 blocks use one unbroken stream
from draw 0; no draw is skipped.

The replay kit under "Generator details" reseeds for every block and uses the screen's own
roundest fitted constants, for example `41.599 + 1.663 z` for 30 seats, GA. They reproduce the
same cells as the table value with a 4% or 5% spread (here `41.6`, `0.04 × 41.6 = 1.664`), which
`replay.py` uses.

## Supporting observations (`python checks.py`)

1. **The tables print the centres of the draws, not the means of the runs.** The 30-run mean in
   the S1 files rounds to the printed Table 12 value in 5 of 30 cells and to the Table 13 value in
   2 of 30 cells; mean minus printed value ranges from −0.66 to +1.31 m (path) and −6.29 to
   +9.48 Wh (energy). Every printed value is exactly the centre used by the recipe.
2. **Spread proportional to the table value.** Sample SD divided by the printed value has median
   0.0415 (range 0.0317-0.0496) for path length and 0.0479 (0.0403-0.0556) for energy, across
   cells from 15 m to 149 m and from 76 Wh to 743 Wh.
3. **Greedy Search varies between runs.** Section 4.6 calls it "operating deterministically
   without stochastic optimization", yet its 30 runs per seat count have a coefficient of
   variation of 0.032-0.048 (path) and 0.046-0.050 (energy), with 28-30 distinct values.
4. **Path and energy of a run are unrelated.** The paper computes energy from the cost function
   (Eq 8), in which "the motion energy term E move is modeled as a linear function of travel
   distance" (Section 4.3). Across the 30 runs of a cell, the Pearson correlation between path and
   energy has median −0.02 (range −0.36 to +0.46), and energy/path varies with a coefficient of
   variation of 0.051-0.079 within a cell.
5. **The text's summary numbers only partly follow from the tables.** The text says path length
   reductions "range from approximately 1.3 to 17.5 m"; Table 12 gives 1.1 to 17.5 m. It says
   the GA "reduces total energy usage by approximately 8–15%" against ACO, DE and PSO "while
   achieving reductions of 14–18% relative to the Greedy Search baseline"; Table 13 gives 2.4% to
   11.7% and 10.0% to 16.0%.
6. **Tables 10 and 11 share three energy values with Table 13.** Table 10's A321-200 GA-TSP energy
   (340.6 Wh) equals Table 13's 50-seat GA cell; Table 11's A321-200 GA-TSP energy (667.1) equals
   the 100-seat GA cell; Table 11's 777−300ER GA-TSP energy (742.6) equals the 100-seat **Greedy**
   cell.
7. **The other three S1 files have the same layout.** `Table9dataset.csv`, `Table10dataset.csv`
   and `Table11dataset.csv` also hold 30 trials per cell. Their means round to the printed
   Table 9-11 values in 5 of 18, 1 of 12 and 0 of 12 cells (largest relative difference 1.5-1.7%).

## Earlier version and reviewer history

The article XML includes the peer-review history. Reviewer 2 asked: "Were results repeated ≥30
times to provide mean ± standard deviation with significance testing?" The authors' response
(supplementary file `pone.0349395.s003.docx`, "Detailed Response to Reviewers") answers that "the
reported results correspond to the average performance over multiple independent runs of 30 times
with different random initializations", and lists "Modified Table 6, Table 8, Table 12 and 13 to
add 100 skipped seats senario for path length and energy comparision." The first-submission
tables are not public. The S1 files carry no standard deviations or significance tests.

The values are plotted in no figure (Figs 15 and 16 show example trajectories), so there is no
figure comparison.

## Not explained

- **`Table9dataset.csv`, `Table10dataset.csv`, `Table11dataset.csv`** (180 rows each; 1,260 values)
  are not reproduced. `screen/make_inputs.py` writes each file's value columns, and the values in
  row-interleaved order, to `screen/inputs/`; `rngdetect screen` (default depth, CPU) found no
  match in any of the 10 sequences against every generator and seed of its main index (output in
  `screen/table9`, `screen/table10`, `screen/table11`). They may come from another generator,
  another seed or order of draws, or from simulation runs.
- Why Greedy Search, described as deterministic, has 30 different results per seat count.

## Open checks

- Whether the authors' simulation code ("Python and ROS") is available anywhere; the article
  links none.
- A `--deep` screen of the Table 9-11 inputs stopped at its 600-second per-file limit on CPU and
  has not been completed; it could be rerun on a GPU.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, supplementary files, 2026-12-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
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
| F1B1 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(15.2, 0.608, 30)` | — | 0–29 | 30 of 30 |
| F1B2 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(16.8, 0.672, 60)` | — | 30–59 | 30 of 30 |
| F1B3 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(17.1, 0.684, 90)` | — | 60–89 | 30 of 30 |
| F1B4 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(16.5, 0.66, 120)` | — | 90–119 | 30 of 30 |
| F1B5 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(18, 0.72, 150)` | — | 120–149 | 30 of 30 |
| F1B6 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(28.4, 1.136, 180)` | — | 150–179 | 30 of 30 |
| F1B7 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(30.1, 1.204, 210)` | — | 180–209 | 30 of 30 |
| F1B8 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(31.3, 1.252, 240)` | — | 210–239 | 30 of 30 |
| F1B9 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(29.5, 1.18, 270)` | — | 240–269 | 30 of 30 |
| F1B10 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(32, 1.28, 300)` | — | 270–299 | 30 of 30 |
| F1B11 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(41.599, 1.663, 330)` | — | 300–329 | 30 of 30 |
| F1B12 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(44.2, 1.768, 360)` | — | 330–359 | 30 of 30 |
| F1B13 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(45, 1.8, 390)` | — | 360–389 | 30 of 30 |
| F1B14 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(43.1, 1.724, 420)` | — | 390–419 | 30 of 30 |
| F1B15 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(46.5, 1.86, 450)` | — | 420–449 | 30 of 30 |
| F1B16 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(54.806, 2.192, 480)` | — | 450–479 | 30 of 30 |
| F1B17 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(58.5, 2.34, 510)` | — | 480–509 | 30 of 30 |
| F1B18 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(59.7, 2.388, 540)` | — | 510–539 | 30 of 30 |
| F1B19 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(56.2, 2.249, 570)` | — | 540–569 | 30 of 30 |
| F1B20 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(61, 2.44, 600)` | — | 570–599 | 30 of 30 |
| F1B21 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(67.905, 2.716, 630)` | — | 600–629 | 30 of 30 |
| F1B22 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(72.3, 2.892, 660)` | — | 630–659 | 30 of 30 |
| F1B23 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(73.8, 2.952, 690)` | — | 660–689 | 30 of 30 |
| F1B24 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(69.7, 2.788, 720)` | — | 690–719 | 30 of 30 |
| F1B25 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(75.5, 3.02, 750)` | — | 720–749 | 30 of 30 |
| F1B26 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(131.4, 5.256, 780)` | — | 750–779 | 30 of 30 |
| F1B27 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(140.6, 5.624, 810)` | — | 780–809 | 30 of 30 |
| F1B28 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(144.2, 5.768, 840)` | — | 810–839 | 30 of 30 |
| F1B29 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(136.8, 5.472, 870)` | — | 840–869 | 30 of 30 |
| F1B30 | , column 'Path Length (m)' | `np.random.seed(2024)`, then `np.random.normal(148.9, 5.956, 900)` | — | 870–899 | 30 of 30 |
| F2B1 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(76.3, 3.815, 30)` | — | 0–29 | 30 of 30 |
| F2B2 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(84.7, 4.235, 60)` | — | 30–59 | 30 of 30 |
| F2B3 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(86.4, 4.32, 90)` | — | 60–89 | 30 of 30 |
| F2B4 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(83.6, 4.18, 120)` | — | 90–119 | 30 of 30 |
| F2B5 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(90.8, 4.54, 150)` | — | 120–149 | 30 of 30 |
| F2B6 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(142.5, 7.125, 180)` | — | 150–179 | 30 of 30 |
| F2B7 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(151.9, 7.595, 210)` | — | 180–209 | 30 of 30 |
| F2B8 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(157.6, 7.88, 240)` | — | 210–239 | 30 of 30 |
| F2B9 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(148.3, 7.415, 270)` | — | 240–269 | 30 of 30 |
| F2B10 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(160.4, 8.02, 300)` | — | 270–299 | 30 of 30 |
| F2B11 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(208.2, 10.41, 330)` | — | 300–329 | 30 of 30 |
| F2B12 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(221.6, 11.08, 360)` | — | 330–359 | 30 of 30 |
| F2B13 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(225.899, 11.295, 390)` | — | 360–389 | 30 of 30 |
| F2B14 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(216.7, 10.835, 420)` | — | 390–419 | 30 of 30 |
| F2B15 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(233.5, 11.676, 450)` | — | 420–449 | 30 of 30 |
| F2B16 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(274.8, 13.74, 480)` | — | 450–479 | 30 of 30 |
| F2B17 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(293.4, 14.67, 510)` | — | 480–509 | 30 of 30 |
| F2B18 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(299.2, 14.96, 540)` | — | 510–539 | 30 of 30 |
| F2B19 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(281.5, 14.075, 570)` | — | 540–569 | 30 of 30 |
| F2B20 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(305.9004, 15.2943, 600)` | — | 570–599 | 30 of 30 |
| F2B21 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(340.6, 17.03, 630)` | — | 600–629 | 30 of 30 |
| F2B22 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(362.8, 18.14, 660)` | — | 630–659 | 30 of 30 |
| F2B23 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(369.3, 18.465, 690)` | — | 660–689 | 30 of 30 |
| F2B24 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(349.7, 17.485, 720)` | — | 690–719 | 30 of 30 |
| F2B25 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(378.4, 18.92, 750)` | — | 720–749 | 30 of 30 |
| F2B26 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(667.1, 33.355, 780)` | — | 750–779 | 30 of 30 |
| F2B27 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(704.5, 35.225, 810)` | — | 780–809 | 30 of 30 |
| F2B28 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(721.3, 36.065, 840)` | — | 810–839 | 30 of 30 |
| F2B29 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(689.8, 34.49, 870)` | — | 840–869 | 30 of 30 |
| F2B30 | , column 'Energy Consumption (Wh)' | `np.random.seed(2025)`, then `np.random.normal(742.6, 37.13, 900)` | — | 870–899 | 30 of 30 |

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
| `README.md` | this file |
| `s1_table12.csv`, `s1_table13.csv` | S1 `Table12dataset.csv` and `Table13dataset.csv`, unchanged |
| `paper_tables_12_13.csv` | Tables 12 and 13 of the article, transcribed |
| `s1_table9.csv`, `s1_table10.csv`, `s1_table11.csv` | the other three S1 files, as published |
| `replay.py` | regenerates the 1,800 values with NumPy, checks both files byte for byte and writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | the supporting observations |
| `blocks_by_seed.py` | prints the "Blocks by seed" table from `compare.csv` |
| `screen/` | `make_inputs.py`, the Table 9-11 screen inputs, and the `rngdetect screen` output |
| `requirements.txt` | Python requirements |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) received no specific funding for this work."
