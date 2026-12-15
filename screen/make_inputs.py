"""Write numeric-only screen inputs for the S1 Table 9-11 files: each value column on its own,
plus the row-interleaved order (all of a row's values, then the next row)."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
for t in (9, 10, 11):
    rows = list(csv.DictReader(open(HERE.parent / f"s1_table{t}.csv", newline="")))
    cols = list(rows[0])[2:]
    inter = [r[c] for r in rows for c in cols]
    n = len(inter)
    with open(HERE / "inputs" / f"table{t}_columns.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols + ["row_interleaved"])
        for i in range(n):
            w.writerow([rows[i][c] if i < len(rows) else "" for c in cols] + [inter[i]])
