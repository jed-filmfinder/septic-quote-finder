"""
Demand-side signal: how much search interest exists for a trade/town combo.

Two sources, used in priority order:

1. keyword_planner.csv — if you export "[trade] [town]" keyword volumes
   from Google Keyword Planner (free, needs a Google Ads account, no
   spend required) and drop the CSV in data/, this script merges in the
   real monthly search volume. This is the authoritative number.

2. Google Trends (via pytrends, free, no API key) — gives a 0-100
   relative-interest score, not absolute volume. Used as a fallback/
   cross-check when you haven't exported Keyword Planner data, or to
   sanity-check it. Trends can rate-limit if you hit it too fast, so
   this includes backoff and is slow by design — expect ~1-2s/query.
"""

import time
from typing import Optional

import pandas as pd

try:
    from pytrends.request import TrendReq
except ImportError:
    TrendReq = None


def load_keyword_planner_csv(path: str) -> dict:
    """
    Expects a CSV with at least columns: Keyword, Avg. monthly searches
    (the raw export from Google Keyword Planner, column names may need
    light cleanup — Keyword Planner sometimes prefixes rows with
    metadata; strip those before passing the path in).
    Returns {keyword_lowercase: monthly_volume}
    """
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        return {}

    df.columns = [c.strip() for c in df.columns]
    keyword_col = next((c for c in df.columns if "keyword" in c.lower()), None)
    volume_col = next((c for c in df.columns if "search" in c.lower()), None)
    if not keyword_col or not volume_col:
        return {}

    out = {}
    for _, row in df.iterrows():
        kw = str(row[keyword_col]).strip().lower()
        vol = row[volume_col]
        try:
            vol = int(str(vol).replace(",", "").split("-")[0])  # KP gives ranges like "10K-100K"
        except (ValueError, TypeError):
            continue
        out[kw] = vol
    return out


_trends_client = None


def _get_trends_client():
    global _trends_client
    if _trends_client is None and TrendReq is not None:
        _trends_client = TrendReq(hl="en-GB", tz=0)
    return _trends_client


def get_trends_score(trade: str, town: str, retries: int = 2) -> Optional[int]:
    """Relative search interest 0-100 for '[trade] [town]' over the last 12 months, UK."""
    client = _get_trends_client()
    if client is None:
        return None

    query = f"{trade} {town}"
    for attempt in range(retries + 1):
        try:
            client.build_payload([query], timeframe="today 12-m", geo="GB")
            data = client.interest_over_time()
            if data.empty or query not in data.columns:
                return 0
            return int(data[query].mean())
        except Exception:
            if attempt < retries:
                time.sleep(3 * (attempt + 1))
            else:
                return None
    return None


def get_demand_signal(trade: str, town: str, kp_lookup: dict) -> dict:
    kw = f"{trade} {town}".lower()
    kp_volume = kp_lookup.get(kw)
    trends_score = None if kp_volume is not None else get_trends_score(trade, town)
    return {"kp_monthly_volume": kp_volume, "trends_score": trends_score}
