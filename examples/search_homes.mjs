#!/usr/bin/env node
/**
 * Quickstart: call Zillow Search Scraper on Apify via Node.js >= 18 fetch.
 * Usage: APIFY_TOKEN=... node examples/search_homes.mjs "Austin, TX" forSale 3
 */
const token = (process.env.APIFY_TOKEN || "").trim();
if (!token) {
  console.error("Set APIFY_TOKEN from https://console.apify.com/settings/integrations");
  process.exit(1);
}

const location = process.argv[2] || "Austin, TX";
const listingType = process.argv[3] || "forSale";
const maxResults = Number(process.argv[4] || 3);

const url = "https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json";
const res = await fetch(url, {
  method: "POST",
  headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json", Accept: "application/json" },
  body: JSON.stringify({ locations: [location], listingType, maxResults, daysOnZillow: "any", includeDetails: false }),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

const items = await res.json();
console.log(JSON.stringify(items, null, 2));
