# Zillow Search Scraper n8n & Make Workflow Templates for Apify (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [Zillow Search Scraper - Homes For Sale & Sold by City or ZIP](https://apify.com/benthepythondev/zillow-scraper) on Apify. Each template calls `POST https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json` with your `APIFY_TOKEN` Bearer header and returns structured US Zillow for-sale or recently sold listings (27 search fields per row, plus ~40 optional detail fields) with automatic map tiling and no 500-result limit.

- **Apify Actor:** [benthepythondev/zillow-scraper](https://apify.com/benthepythondev/zillow-scraper) (Actor ID `SSFnU95bEOUwyqliq`, 953 total runs, 29/29 succeeded in the last 30 days, build `1.0.23`)
- **Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion MCP server:** [benthepythondev00/apify-zillow-scraper-mcp](https://github.com/benthepythondev00/apify-zillow-scraper-mcp)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `p5zYZPdMUfU5ZQbJS`, dataset `raP9zt24GkYXbM5NX`, 3 Austin, TX homes for sale)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| Daily New Listings Alert | `workflows/n8n/zillow-new-listings-alert.json` | `workflows/make/zillow-new-listings-alert.blueprint.json` | Scheduled daily `daysOnZillow: "1"` scan computing `pricePerSqft` and sorting newest listings first for Slack, Sheets, or CRM alerts |
| Sold Comps Underwriting Tracker | `workflows/n8n/zillow-sold-comps-tracker.json` | `workflows/make/zillow-sold-comps-tracker.blueprint.json` | Weekly `listingType: "sold"` pull (`daysOnZillow: "30"`) computing `pricePerSqft`, `taxRatioPct`, and `belowTaxAssessed` flags for comp sheets |
| Agent & Broker Leads Enricher | `workflows/n8n/zillow-agent-leads-enricher.json` | `workflows/make/zillow-agent-leads-enricher.blueprint.json` | Daily territory scan with `includeDetails: true` extracting `agentName`, `agentPhone`, `brokerName`, `mlsId`, and territory median price comparison |

## How to import into n8n (3 steps)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/zillow-scraper).
2. In n8n, set the `APIFY_TOKEN` environment variable (or replace `={{ 'Bearer ' + $env.APIFY_TOKEN }}` in the HTTP Request node header with your Apify Bearer credential).
3. Open a new workflow in n8n, select **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_APIFY_TOKEN}}` in the `Authorization` header with your token from [Apify Console Integrations](https://console.apify.com/settings/integrations).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"locations":["Austin, TX"],"listingType":"forSale","maxResults":3,"daysOnZillow":"any","includeDetails":false}'
```

### Node.js (`examples/search_homes.mjs`) and Python (`examples/search_homes.py`)

```bash
APIFY_TOKEN=YOUR_APIFY_TOKEN node examples/search_homes.mjs "Austin, TX" forSale 3
APIFY_TOKEN=YOUR_APIFY_TOKEN python3 examples/search_homes.py "Austin, TX" forSale 3
```

## Live sample response (verified 2026-12-25)

The full 3-listing JSON dataset from Apify run `p5zYZPdMUfU5ZQbJS` (dataset `raP9zt24GkYXbM5NX`, build `1.0.23`) is committed in `examples/live-sample-response.json`. Excerpt for ZPID `64737798`:

```json
{
  "zpid": "64737798",
  "listingType": "home",
  "url": "https://www.zillow.com/homedetails/11724-Dunfries-Ln-Austin-TX-78754/64737798_zpid/",
  "homeStatus": "FOR_SALE",
  "statusText": "Active",
  "price": 385000,
  "address": "11724 Dunfries Ln, Austin, TX 78754",
  "city": "Austin",
  "state": "TX",
  "zip": "78754",
  "bedrooms": 5,
  "bathrooms": 3,
  "livingArea": 3037,
  "lotSize": 7187,
  "homeType": "SINGLE_FAMILY",
  "daysOnZillow": 14,
  "taxAssessedValue": 405000,
  "brokerName": "LPT Realty LLC - Ascend Group",
  "has3DTour": true,
  "detailsLevel": "search"
}
```

## Apify pay-per-event pricing

Verified from [Zillow Search Scraper on Apify](https://apify.com/benthepythondev/zillow-scraper) on 2026-12-25:

| Apify Plan | Per Saved Listing (`apify-default-dataset-item`) | Per 1,000 Listings | Optional Property Details (`property-details`) | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|---|
| Free | $0.002 | $2.00 | +$0.003 ($5.00/1k total) | $0.00005 |
| Bronze | $0.0019 | $1.90 | +$0.00285 ($4.75/1k total) | $0.0000475 |
| Silver | $0.0018 | $1.80 | +$0.0027 ($4.50/1k total) | $0.000045 |
| Gold, Platinum, Diamond | $0.0017 | $1.70 | +$0.00255 ($4.25/1k total) | $0.0000425 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these workflows require a Zillow account or headless browser?
No. All authentication uses your Apify API token (`APIFY_TOKEN`). This repository is independent and not affiliated with Zillow.

### Can I connect Google Sheets, Airtable, or Slack to the output?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat columns (`zpid`, `address`, `zip`, `price`, `bedrooms`, `bathrooms`, `livingArea`, `pricePerSqft`, `daysOnZillow`, `brokerName`, `url`) ready to map into Google Sheets, Airtable, Notion, HubSpot, or Slack.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/apify-zillow-scraper-mcp](https://github.com/benthepythondev00/apify-zillow-scraper-mcp).
