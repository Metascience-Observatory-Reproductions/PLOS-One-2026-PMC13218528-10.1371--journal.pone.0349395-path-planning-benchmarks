"""Regenerate the 1,800 per-run values of the S1 files Table12dataset.csv and Table13dataset.csv.

Recipe (NumPy legacy generator, one seed per file):
  path length: np.random.seed(2024); for each seat count and algorithm in file order,
               np.round(np.random.normal(m, 0.04 * m, 30), 2), m = the Table 12 value
  energy:      np.random.seed(2025); the same with 0.05 * m, m = the Table 13 value

Reads s1_table12.csv and s1_table13.csv (the S1 files, unchanged), writes compare.csv and exits
non-zero unless every published value equals the generated value rounded to 2 decimals. It also
rebuilds each file's text from the rounded values and reports whether it equals the published
file byte for byte.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

SEATS = [10, 20, 30, 40, 50, 100]
ALGORITHMS = ["GA", "ACO", "DE", "PSO", "Greedy"]          # file order = table column order
N_RUNS = 30

# Printed in the paper's Table 12 (path length, m) and Table 13 (energy, Wh),
# one row per seat count, columns Proposed GA, ACO, DE, PSO, Greedy Search.
TABLE_12 = {10: [15.2, 16.8, 17.1, 16.5, 18.0], 20: [28.4, 30.1, 31.3, 29.5, 32.0],
            30: [41.6, 44.2, 45.0, 43.1, 46.5], 40: [54.8, 58.5, 59.7, 56.2, 61.0],
            50: [67.9, 72.3, 73.8, 69.7, 75.5], 100: [131.4, 140.6, 144.2, 136.8, 148.9]}
TABLE_13 = {10: [76.3, 84.7, 86.4, 83.6, 90.8], 20: [142.5, 151.9, 157.6, 148.3, 160.4],
            30: [208.2, 221.6, 225.9, 216.7, 233.5], 40: [274.8, 293.4, 299.2, 281.5, 305.9],
            50: [340.6, 362.8, 369.3, 349.7, 378.4], 100: [667.1, 704.5, 721.3, 689.8, 742.6]}


def generate(seed, table, sd_fraction):
    """Seed once; one block of 30 normal draws per (seat count, algorithm), in file order."""
    rs = np.random.RandomState(seed)                       # same stream as np.random.seed(seed)
    out = []
    for seats in SEATS:
        for algorithm, mean in zip(ALGORITHMS, table[seats]):
            block = rs.normal(mean, sd_fraction * mean, N_RUNS)
            for run, value in enumerate(block, start=1):
                out.append((seats, algorithm, run, float(value)))
    return out


def diff_text(published, generated):
    d = published - generated
    return "0" if d == 0 else f"{d:.2e}"


def main():
    with open(HERE / "s1_table12.csv", newline="") as f:
        rows12 = list(csv.DictReader(f))
    with open(HERE / "s1_table13.csv", newline="") as f:
        rows13 = list(csv.DictReader(f))
    rows = []
    for i, (a, b) in enumerate(zip(rows12, rows13), start=2):   # csv_row = row number in the files
        assert [a[k] for k in ("Target Seats", "Algorithm", "Trial")] == \
               [b[k] for k in ("Target Seats", "Algorithm", "Trial")]
        rows.append({"csv_row": str(i), **a, "Energy Consumption (Wh)": b["Energy Consumption (Wh)"]})
    path = generate(2024, TABLE_12, 0.04)
    energy = generate(2025, TABLE_13, 0.05)
    assert len(rows) == len(path) == len(energy) == 900

    n_ok = {"Path Length (m)": 0, "Energy Consumption (Wh)": 0}
    out_rows = []
    for row, p, e in zip(rows, path, energy):
        key = (int(row["Target Seats"]), row["Algorithm"], int(row["Trial"]))
        if key != p[:3] or key != e[:3]:
            sys.exit(f"row order differs at csv row {row['csv_row']}: {key} vs {p[:3]}")
        out = {"csv_row": row["csv_row"], "Target Seats": key[0], "Algorithm": key[1], "Trial": key[2]}
        for col, gen in (("Path Length (m)", p[3]), ("Energy Consumption (Wh)", e[3])):
            pub = float(row[col])
            if pub == round(gen, 2):
                n_ok[col] += 1
            else:
                print(f"MISMATCH csv row {row['csv_row']} {col}: published {row[col]}, generated {gen!r}")
            out[f"{col}_published"] = row[col]
            out[f"{col}_generated"] = repr(gen)
            out[f"{col}_diff"] = diff_text(pub, gen)
        out_rows.append(out)

    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)

    print(f"Table12dataset.csv, Path Length (m), seed 2024, sd = 4% of the Table 12 value: "
          f"{n_ok['Path Length (m)']} of 900 reproduced")
    print(f"Table13dataset.csv, Energy Consumption (Wh), seed 2025, sd = 5% of the Table 13 value: "
          f"{n_ok['Energy Consumption (Wh)']} of 900 reproduced")
    identical = []
    for fname, head, gen in (("s1_table12.csv", "Path Length (m)", path),
                             ("s1_table13.csv", "Energy Consumption (Wh)", energy)):
        text = f"Target Seats,Algorithm,Trial,{head}\n" + "".join(
            f"{s},{a},{t},{round(v, 2)}\n" for s, a, t, v in gen)
        identical.append((HERE / fname).read_bytes() == text.encode())
    print(f"both files rebuilt byte for byte from the rounded draws: {all(identical)}")
    total = sum(n_ok.values())
    print(f"{total} of 1800 published values reproduced exactly (2 decimals); compare.csv written.")
    sys.exit(0 if total == 1800 and all(identical) else 1)


if __name__ == "__main__":
    main()
