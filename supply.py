"""
Supply-side signal: how many businesses already serve a given
trade/town combo, and how good their online presence looks.

Uses two free, no-signup, no-billing OpenStreetMap services:
  - Nominatim: geocodes the town name to lat/lon
  - Overpass API: finds named places/businesses near that point whose
    name matches the trade

This trades off against Google Places: OSM's business coverage is
patchier, especially for small B2B trades that don't always get mapped
(skip hire firms, crane hire, etc.), and "name contains the trade
keyword" is a cruder match than Google's category system. Treat the
counts here as directional, not authoritative — the point is to find
candidates worth checking by hand (a quick Google search/Maps look),
not to skip that step.

Both services ask for a descriptive User-Agent and a light request
rate — this code sleeps between calls to stay well inside their usage
policies (see https://operations.osmfoundation.org/policies/nominatim/
and https://wiki.openstreetmap.org/wiki/Overpass_API#Rules).
"""

import re
import time

import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
# The main public Overpass instance is frequently at capacity (502) under
# any kind of automated/repeated use. Try it, then fall back to mirrors.
OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.openstreetmap.ru/api/interpreter",
]

HEADERS = {"User-Agent": "uk-opportunity-finder/1.0 (personal research script)"}

SEARCH_RADIUS_M = 15000  # 15km around the town center
MAX_RESULTS_CONSIDERED = 20

_geocode_cache = {}


def _geocode_town(town: str):
    if town in _geocode_cache:
        return _geocode_cache[town]

    params = {"q": f"{town}, UK", "format": "json", "limit": 1, "countrycodes": "gb"}
    try:
        resp = requests.get(NOMINATIM_URL, params=params, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        results = resp.json()
    except requests.RequestException:
        results = []

    time.sleep(1.0)  # Nominatim usage policy: max 1 request/second

    if not results:
        _geocode_cache[town] = None
        return None

    coords = (float(results[0]["lat"]), float(results[0]["lon"]))
    _geocode_cache[town] = coords
    return coords


def _overpass_query(lat: float, lon: float, trade_regex: str, retries: int = 2) -> dict:
    """Returns {"elements": [...], "error": None} or {"elements": [], "error": "..."}."""
    query = f"""
    [out:json][timeout:25];
    (
      node(around:{SEARCH_RADIUS_M},{lat},{lon})["name"~"{trade_regex}",i];
      way(around:{SEARCH_RADIUS_M},{lat},{lon})["name"~"{trade_regex}",i];
    );
    out center tags;
    """
    last_error = None
    for url in OVERPASS_URLS:
        for attempt in range(retries + 1):
            try:
                resp = requests.post(url, data={"data": query}, headers=HEADERS, timeout=30)
                if resp.status_code == 502:
                    last_error = f"{url}: 502 at capacity"
                    time.sleep(2 * (attempt + 1))
                    continue
                resp.raise_for_status()
                return {"elements": resp.json().get("elements", []), "error": None}
            except requests.RequestException as e:
                last_error = f"{url}: {e}"
                time.sleep(2 * (attempt + 1))
    return {"elements": [], "error": last_error}


def get_supply_signal(trade: str, town: str) -> dict:
    """
    Returns a dict describing local supply for one trade/town combo:
      - listing_count: number of OSM-mapped places whose name matches the trade
      - with_website_count: how many of those have a website/contact:website tag
      - avg_review_count / avg_rating: not available from OSM, left as None
        (OSM doesn't carry review data — cross-check promising candidates
        on Google Maps by hand before building anything)
    A low listing_count and low with_website_count suggests weak supply —
    the gap the business model is looking for. A zero count can also just
    mean OSM hasn't mapped that trade well in that area, so don't read a
    zero as proof of opportunity on its own.
    """
    coords = _geocode_town(town)
    if coords is None:
        return {"error": "geocode_failed", "listing_count": None, "with_website_count": None,
                "avg_review_count": None, "avg_rating": None}

    lat, lon = coords
    # escape regex special chars in the trade string, keep it a loose substring match
    trade_regex = re.escape(trade)
    result = _overpass_query(lat, lon, trade_regex)
    time.sleep(1.0)  # be polite to the shared Overpass instance

    if result["error"]:
        return {"error": result["error"], "listing_count": None, "with_website_count": None,
                "sample_size": None, "avg_review_count": None, "avg_rating": None}

    elements = result["elements"]
    sample = elements[:MAX_RESULTS_CONSIDERED]
    with_website = 0
    for el in sample:
        tags = el.get("tags", {})
        if tags.get("website") or tags.get("contact:website"):
            with_website += 1

    return {
        "listing_count": len(elements),
        "with_website_count": with_website,
        "sample_size": len(sample),
        "avg_review_count": None,
        "avg_rating": None,
    }
