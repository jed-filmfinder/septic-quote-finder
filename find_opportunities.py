"""
UK lead-gen opportunity finder.

Cross-references search demand against local supply for every
trade x town combo, scores the gap, and writes a ranked spreadsheet.

Usage:
    python find_opportunities.py
    python find_opportunities.py --trades data/trades.csv --towns data/towns.csv --limit 50

Requires:
    pip install -r requirements.txt
    cp .env.example .env   # then fill in GOOGLE_PLACES_API_KEY

Supply data comes from free OpenStreetMap services (Nominatim +
Overpass) — no API key, no billing. Pass --skip-supply to skip it
anyway for a faster demand-only run.
"""

import argparse
import os
import sys
import time

import pandas as pd
from dotenv import load_dotenv

from supply import get_supply_signal
from demand import get_demand_signal, load_keyword_planner_csv

load_dotenv()


def score_row(row: dict) -> float:
    """
    Higher score = bigger gap (demand high, supply weak).

    Demand side: prefer real Keyword Planner volume; fall back to
    Trends score scaled roughly into the same range.
    Supply side: fewer listings and fewer with websites = weaker
    supply = higher opportunity. Penalize towns with many
    well-reviewed, website-having competitors.
    """
    demand = row.get("kp_monthly_volume")
    if demand is None:
        trends = row.get("trends_score") or 0
        demand = trends * 3  # rough scale: Trends 0-100 -> approx monthly-search-ish units

    listing_count = row.get("listing_count")
    with_website_count = row.get("with_website_count")

    if listing_count is None:
        # no supply data available — score on demand alone, flagged lower confidence
        return demand * 0.5

    # Supply "strength" — weighted toward how many competitors have a
    # real website, since that's who you're actually competing with on SEO.
    supply_strength = (with_website_count or 0) * 3 + max(listing_count - (with_website_count or 0), 0) * 0.5

    # Avoid divide-by-zero; a supply_strength of 0 with real demand is the dream case.
    gap_score = demand / (supply_strength + 1)
    return round(gap_score, 2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trades", default="data/trades.csv")
    parser.add_argument("--towns", default="data/towns.csv")
    parser.add_argument("--kp-csv", default="data/keyword_planner.csv",
                         help="Optional Google Keyword Planner export")
    parser.add_argument("--limit", type=int, default=None,
                         help="Cap total combos processed (useful for a cheap test run)")
    parser.add_argument("--out", default="output/opportunities.xlsx")
    parser.add_argument("--skip-supply", action="store_true",
                         help="Skip OSM supply lookups entirely (demand-only, faster)")
    parser.add_argument("--skip-demand", action="store_true",
                         help="Skip Google Trends lookups entirely (supply-only, much faster — "
                              "Trends is the slow/rate-limited part, not Overpass)")
    args = parser.parse_args()

    trades = pd.read_csv(args.trades)["trade"].tolist()
    towns = pd.read_csv(args.towns)["town"].tolist()
    kp_lookup = load_keyword_planner_csv(args.kp_csv)

    use_supply = not args.skip_supply
    if not use_supply:
        print("--skip-supply passed — running demand-only. Supply columns will be blank.",
              file=sys.stderr)
    else:
        print("Using free OSM Nominatim/Overpass for supply data — no API key, no billing. "
              "This is slower (rate-limited to ~1 request/sec per service) and less complete "
              "than Google Places, so treat results as a shortlist to verify by hand.",
              file=sys.stderr)

    combos = [(t, w) for t in trades for w in towns]
    if args.limit:
        combos = combos[: args.limit]

    rows = []
    total = len(combos)
    for i, (trade, town) in enumerate(combos, 1):
        print(f"[{i}/{total}] {trade} — {town}", file=sys.stderr)

        if args.skip_demand:
            demand = {"kp_monthly_volume": kp_lookup.get(f"{trade} {town}".lower()), "trends_score": None}
        else:
            demand = get_demand_signal(trade, town, kp_lookup)

        supply = {}
        if use_supply:
            supply = get_supply_signal(trade, town)

        row = {"trade": trade, "town": town, **demand, **supply}
        row["gap_score"] = score_row(row)
        rows.append(row)

    df = pd.DataFrame(rows)
    df = df.sort_values("gap_score", ascending=False).reset_index(drop=True)
    df.insert(0, "rank", df.index + 1)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    df.to_excel(args.out, index=False)
    print(f"\nWrote {len(df)} ranked opportunities to {args.out}", file=sys.stderr)
    print("\nTop 10:", file=sys.stderr)
    print(df.head(10).to_string(index=False), file=sys.stderr)


if __name__ == "__main__":
    main()
