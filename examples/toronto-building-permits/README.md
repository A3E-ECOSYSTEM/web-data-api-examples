# Toronto Building Permits: Python and curl example

Permit type, work, status, address, dates, construction cost, new dwelling units and builder. US$3.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/toronto-building-permits?utm_source=github&utm_medium=readme&utm_campaign=examples)**

Guide: [step-by-step walkthrough](https://a3eecosystem.com/blog/pull-toronto-building-permit-data?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Ready-made setups

Open one, press start, then change the filters:

- [Get leads from new house permits in Toronto](https://apify.com/a3eautomatehub/toronto-building-permits/examples/toronto-new-house-permits?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find restaurant construction projects in Toronto](https://apify.com/a3eautomatehub/toronto-building-permits/examples/toronto-restaurant-construction-projects?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find Toronto construction projects over $1 million](https://apify.com/a3eautomatehub/toronto-building-permits/examples/toronto-projects-over-1-million?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "permitTypes": [
    "New Houses"
  ],
  "minEstimatedCost": 500000,
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/toronto-building-permits --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~toronto-building-permits/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"permitTypes": ["New Houses"], "minEstimatedCost": 500000, "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "permitNumber": "26 285936 BLD",
  "revisionNumber": "00",
  "permitType": "New Houses",
  "structureType": "3+ Unit - Detached",
  "work": "New Building",
  "status": "Application Acceptable",
  "address": "414 MELROSE ST, Toronto, ON",
  "postalPrefix": "M8Z",
  "wardGrid": "W0332",
  "geoId": "1018312",
  "applicationDate": "2026-12-21",
  "issuedDate": null,
  "completedDate": null,
  "description": "Proposal to construct new 3-storey detached fourplex with basement, front porch, rear deck and side balconies. Existing dwelling to be demolished. Rear yard...",
  "currentUse": "Sfd Detached",
  "proposedUse": "Fourplex With Garden Suite",
  "dwellingUnitsCreated": 4,
  "dwellingUnitsLost": 0,
  "estimatedConstructionCost": 1500000,
  "builderName": "(in your results)",
  "sourceUrl": "https://open.toronto.ca/dataset/building-permits-active-permits/"
}
```

[All examples](../../README.md)
