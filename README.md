# UK Opportunity Finder

**→ See [PLAN.md](PLAN.md) for the actual business built from this: a live
septic tank emptying lead-gen site at
https://jed-filmfinder.github.io/septic-quote-finder/, the monetization
plan, and next steps.** Everything below is the research tool used to
find that niche.

Finds UK trade/town combos where search demand outweighs local supply —
the same gap-hunting approach as the crane-hire-in-Laredo example, run
over a list of trades and towns instead of one AI doing it in one shot.

## What it does

For every (trade, town) pair:
- **Demand**: real Google Keyword Planner search volume if you provide
  it, else a free Google Trends relative-interest score
- **Supply**: via free OpenStreetMap services (Nominatim + Overpass) —
  how many businesses are mapped under that name near the town, how
  many have a website tag
- **Gap score**: demand ÷ supply strength, ranked highest first

No API keys, no billing, no account needed anywhere in this pipeline.

Output: `output/opportunities.xlsx`, ranked, ready to scan for your
next crane-hire-equivalent.

**Trade-off to know going in:** OpenStreetMap's business coverage is
patchier than Google's, especially for small B2B trades that don't
always get mapped there (skip hire firms, crane hire, etc.), and the
match is "business name contains the trade phrase," not a proper
category system. Treat `listing_count` as directional — a shortlist to
check by hand on Google Maps, not a final verdict. A 0 count can mean
"no competition" or just "OSM hasn't mapped this trade here" — you
can't tell which from the number alone, so always verify top
candidates manually before acting on them.

## Setup

```bash
cd uk-opportunity-finder
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

That's it — no `.env` setup required to get supply data now. `.env.example`
is still there in case you want to add a paid data source later for more
complete supply numbers.

### Get real search volume (optional but recommended)
Keyword Planner itself has no clean free API without a full Google Ads
OAuth setup, so the practical path is:
1. Create a free Google Ads account (no campaign spend needed) at
   ads.google.com/keywordplanner
2. Enter your trade/town keyword list (or just enter a few trades —
   Keyword Planner auto-suggests related/geo variants)
3. Export the results as CSV
4. Save it as `data/keyword_planner.csv`
5. The script will auto-detect and use it instead of the Trends fallback

Without this, the script falls back to Google Trends (free, automatic,
no setup) — it gives you *relative* interest, not real monthly search
volume, so treat early runs as a way to shortlist candidates to verify
in Keyword Planner by hand before you commit to building anything.

## Running it

```bash
# quick test run first — 10 combos
python find_opportunities.py --limit 10

# full run — everything is free, but OSM's usage policy caps requests
# at ~1/second, so 20 trades x 65 towns (1300 combos) takes roughly
# 45-60 minutes. Let it run in the background.
python find_opportunities.py
```

Edit `data/trades.csv` and `data/towns.csv` to change what gets scanned.
Both are plain CSVs — add/remove rows freely. The defaults lean toward
market towns and B2B/physical trades (skip hire, scaffolding, tree
surgery, plant hire, etc.) because that's where the Laredo-crane-style
gap — real demand, thin/absent local competition — is most likely to
still exist in the UK. Big cities are usually already saturated by
Checkatrade/MyBuilder-listed operators.

## Reading the output

Sort by `gap_score` (already sorted). For each top row, before building
anything:
1. Open `listing_count` and `with_website_count` — if there are 0-2
   listings and none have websites, that's your crane-hire moment
2. Cross-check `kp_monthly_volume` (or `trends_score` if no KP data) in
   Keyword Planner directly, by hand, for your shortlist — don't trust
   Trends scores at face value for an actual go/no-go call
3. **Call 2-3 local operators in that trade/town before building
   anything** — confirm they'd actually pay for leads, and at what price
