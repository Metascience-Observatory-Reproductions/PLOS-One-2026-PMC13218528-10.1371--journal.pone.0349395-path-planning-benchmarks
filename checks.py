"""Consistency checks that need no generator.

Reads the five S1 files (s1_table9.csv to s1_table13.csv) and the printed values of Tables 9-13 (paper_tables_12_13.csv,
and Tables 9-11 typed in below from the article XML), and prints numbered observations.
"""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ALGS = ["GA", "ACO", "DE", "PSO", "Greedy"]
SEATS = [10, 20, 30, 40, 50, 100]
PATH, ENERGY = "Path Length (m)", "Energy Consumption (Wh)"


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


# printed Tables 12 and 13
printed = {}
for r in read("paper_tables_12_13.csv"):
    col = PATH if r["table"] == "Table 12" else ENERGY
    for alg, head in zip(ALGS, ["Proposed GA", "ACO", "DE", "PSO", "Greedy Search"]):
        printed[(col, int(r["Target Seats"]), alg)] = float(r[head])

# the 30 runs per cell
runs = defaultdict(list)
for name, col in (("s1_table12.csv", PATH), ("s1_table13.csv", ENERGY)):
    for r in read(name):
        runs[(col, int(r["Target Seats"]), r["Algorithm"])].append(float(r[col]))

n = 0


def obs(text):
    global n
    n += 1
    print(f"\n{n}. {text}")


# 1. printed table value vs mean of the 30 runs
obs("Tables 12 and 13 print the centres of the normal draws; the means of the 30 runs in S1 mostly differ from them.")
for col, tab in ((PATH, "Table 12"), (ENERGY, "Table 13")):
    diffs, same = [], 0
    for s in SEATS:
        for a in ALGS:
            m = np.mean(runs[(col, s, a)])
            p = printed[(col, s, a)]
            diffs.append(m - p)
            same += round(m, 1) == p
    diffs = np.array(diffs)
    print(f"   {tab} ({col}): the 30-run mean rounds to the printed value in {same} of 30 cells; "
          f"mean minus printed ranges {diffs.min():+.2f} to {diffs.max():+.2f}")
ex = runs[(PATH, 10, "GA")]
print(f"   e.g. 10 seats, GA: printed 15.2 m; the 30 runs in S1 average {np.mean(ex):.3f} m")

# 2. SD as a fixed fraction of the printed value
obs("Every cell's spread is a fixed fraction of its printed value (4% for path length, 5% for energy).")
for col, tab in ((PATH, "Table 12"), (ENERGY, "Table 13")):
    cv = np.array([np.std(runs[(col, s, a)], ddof=1) / printed[(col, s, a)] for s in SEATS for a in ALGS])
    print(f"   {tab}: sample SD / printed value over the 30 cells: median {np.median(cv):.4f}, "
          f"range {cv.min():.4f}-{cv.max():.4f}")

# 3. Greedy is described as deterministic
obs("The Greedy Search runs vary as much as the stochastic optimisers' runs.")
print('   Section 4.6 describes Greedy Search as "operating deterministically without stochastic optimization".')
for col in (PATH, ENERGY):
    cvs = [np.std(runs[(col, s, "Greedy")], ddof=1) / np.mean(runs[(col, s, "Greedy")]) for s in SEATS]
    distinct = [len(set(runs[(col, s, "Greedy")])) for s in SEATS]
    print(f"   {col}: Greedy coefficient of variation per seat count {min(cvs):.3f}-{max(cvs):.3f}; "
          f"distinct values among the 30 runs: {min(distinct)}-{max(distinct)}")

# 4. path and energy of the same run are unrelated
obs("Path length and energy of the same run are uncorrelated, and their ratio varies from run to run.")
print('   Sections 4.3 and 4.6 say energy follows from the cost function (Eq 8), with "E move" "modeled as a linear '
      'function of travel distance".')
rs_, ratio_cv = [], []
for s in SEATS:
    for a in ALGS:
        p = np.array(runs[(PATH, s, a)])
        e = np.array(runs[(ENERGY, s, a)])
        rs_.append(np.corrcoef(p, e)[0, 1])
        ratio_cv.append(np.std(e / p, ddof=1) / np.mean(e / p))
rs_ = np.array(rs_)
print(f"   Pearson r between the 30 runs' path and energy, per cell: median {np.median(rs_):+.2f}, "
      f"range {rs_.min():+.2f} to {rs_.max():+.2f}; |r| > 0.5 in {int((abs(rs_) > 0.5).sum())} of 30 cells")
print(f"   energy / path per run: coefficient of variation within a cell {min(ratio_cv):.3f}-{max(ratio_cv):.3f}")

# 5. the text's reductions follow from the printed tables
obs("The text's reductions, recomputed from the printed Tables 12 and 13, agree only in part.")
d = [printed[(PATH, s, a)] - printed[(PATH, s, "GA")] for s in SEATS for a in ALGS[1:]]
print(f'   "path length reductions ... range from approximately 1.3 to 17.5 m": printed tables give '
      f"{min(d):.1f} to {max(d):.1f} m")
meta = [100 * (1 - printed[(ENERGY, s, "GA")] / printed[(ENERGY, s, a)]) for s in SEATS for a in ("ACO", "DE", "PSO")]
greedy = [100 * (1 - printed[(ENERGY, s, "GA")] / printed[(ENERGY, s, "Greedy")]) for s in SEATS]
print(f'   energy, GA vs ACO/DE/PSO ("approximately 8-15%"): {min(meta):.1f}% to {max(meta):.1f}%')
print(f'   energy, GA vs Greedy ("14-18%"): {min(greedy):.1f}% to {max(greedy):.1f}%')

# 6. Tables 10 and 11 reuse Table 13 numbers
obs("Three energy values of Tables 10 and 11 equal Table 13 cells.")
T10 = {"A321-200 | GA-TSP": (412.1, 340.6), "A321-200 | Zigzag": (487.2, 403.3), "A321-200 | Spiral": (501.0, 425.2),
       "777-300ER | GA-TSP": (585.1, 478.0), "777-300ER | Zigzag": (692.2, 556.3), "777-300ER | Spiral": (728.3, 594.4)}
T11 = {"A321-200 | GA-TSP": (823.4, 667.1), "A321-200 | Zigzag": (11483, 667.7), "A321-200 | Spiral": (12212, 703.6),
       "777-300ER | GA-TSP": (1168.2, 742.6), "777-300ER | Zigzag": (14113, 831.7), "777-300ER | Spiral": (15249, 884.9)}
lookup = defaultdict(list)
for (col, s, a), v in printed.items():
    if col == ENERGY:
        lookup[v].append(f"Table 13, {s} seats, {a}")
for tab, T in (("Table 10", T10), ("Table 11", T11)):
    for cfg, (_, e) in T.items():
        if e in lookup:
            print(f"   {tab}, {cfg}, energy {e}: equals {'; '.join(lookup[e])}")

# 7. Tables 9-11 S1 files: printed values vs the 30-run means
obs("The other S1 files (Tables 9-11) also hold 30 runs per cell; their means often differ from the printed values.")
T9 = {"Sample House 1": (87.7, 46.0, 0.99), "Sample House 2": (93.0, 45.8, 1.08), "B777 Spiral": (86.2, 126.9, 1.01),
      "B777 Zigzag": (81.4, 115.8, 0.99), "A321 Spiral": (86.3, 103.8, 0.99), "A321 Zigzag": (81.2, 95.7, 0.96)}
for name, T in (("s1_table9.csv", T9), ("s1_table10.csv", T10), ("s1_table11.csv", T11)):
    data = read(name)
    key = list(data[0])[0]
    cols = list(data[0])[2:]
    groups = defaultdict(list)
    for r in data:
        groups[r[key]].append(r)
    same = total = 0
    worst = (0, "")
    for g, rs in groups.items():
        assert len(rs) == 30
        for col, p in zip(cols, T[g]):
            m = np.mean([float(r[col]) for r in rs])
            dec = len(str(p).split(".")[1]) if "." in str(p) else 0
            ok = round(m, dec) == p
            same += ok
            total += 1
            rel = abs(m - p) / p
            if rel > worst[0]:
                worst = (rel, f"{g}, {col}: printed {p}, mean {m:.3f}")
    print(f"   {name}: {len(groups)} groups x 30 runs; the mean rounds to the printed value in {same} of {total} cells; "
          f"largest relative difference {100 * worst[0]:.1f}% ({worst[1]})")
print("   No generator reproduces these three files: see screen/table9, screen/table10, screen/table11.")
