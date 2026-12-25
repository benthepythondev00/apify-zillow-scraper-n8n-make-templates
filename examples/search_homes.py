#!/usr/bin/env python3
"""Quickstart: call Zillow Search Scraper on Apify using Python standard library.

Usage: APIFY_TOKEN=... python3 examples/search_homes.py "Austin, TX" forSale 3
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

token = os.environ.get("APIFY_TOKEN", "").strip()
if not token:
    sys.stderr.write("Set APIFY_TOKEN from https://console.apify.com/settings/integrations\n")
    raise SystemExit(1)

location = sys.argv[1] if len(sys.argv) > 1 else "Austin, TX"
listing_type = sys.argv[2] if len(sys.argv) > 2 else "forSale"
max_results = int(sys.argv[3]) if len(sys.argv) > 3 else 3

url = "https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json"
payload = json.dumps({
    "locations": [location],
    "listingType": listing_type,
    "maxResults": max_results,
    "daysOnZillow": "any",
    "includeDetails": False,
}).encode("utf-8")

req = urllib.request.Request(
    url,
    data=payload,
    headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "Accept": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=180) as resp:
    items = json.loads(resp.read().decode("utf-8"))

print(json.dumps(items, indent=2))
