"""Runs supply-only checks on an explicit (trade, town) shortlist CSV, not a full cross-product."""
import sys
import pandas as pd
from supply import get_supply_signal

df = pd.read_csv("data/shortlist_combos.csv")
rows = []
for i, row in df.iterrows():
    trade, town = row["trade"], row["town"]
    print(f"[{i+1}/{len(df)}] {trade} — {town}", file=sys.stderr)
    supply = get_supply_signal(trade, town)
    rows.append({"trade": trade, "town": town, **supply})
    print(f"   -> {supply}", file=sys.stderr)

out = pd.DataFrame(rows)
out.to_csv("output/shortlist_supply.csv", index=False)
print("\nDone. Saved to output/shortlist_supply.csv", file=sys.stderr)
