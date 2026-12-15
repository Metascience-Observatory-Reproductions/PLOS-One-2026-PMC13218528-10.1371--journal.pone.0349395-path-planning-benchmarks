"""Print the README's "Blocks by seed" table from compare.csv (one 30-run block per seat count and algorithm)."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", newline="")))
PATH, ENERGY = "Path Length (m)", "Energy Consumption (Wh)"

print("| seed | generator | file, column | blocks | cells | draws used | S1 rows |")
print("|---|---|---|---|---|---|---|")
total_blocks = total_cells = 0
for seed, sdtxt, file, col in ((2024, "4%", "Table12dataset.csv", PATH), (2025, "5%", "Table13dataset.csv", ENERGY)):
    ok = [r for r in rows if float(r[f"{col}_published"]) == round(float(r[f"{col}_generated"]), 2)]
    blocks = {(r["Target Seats"], r["Algorithm"]) for r in ok}
    first, last = int(ok[0]["csv_row"]), int(ok[-1]["csv_row"])
    print(f"| {seed} | NumPy legacy `normal`, sd = {sdtxt} of the table value | `{file}`, `{col}` | "
          f"{len(blocks)} | {len(ok)} | 0-{len(ok) - 1} | {first}-{last} |")
    total_blocks += len(blocks)
    total_cells += len(ok)
print(f"| **total** | | | **{total_blocks}** | **{total_cells}** | | |")
