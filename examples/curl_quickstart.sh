#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

curl --silent --show-error --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer ${APIFY_TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{"locations":["Austin, TX"],"listingType":"forSale","maxResults":3,"daysOnZillow":"any","includeDetails":false}'
