# Vancouver Building Permits: Python and curl example

Issue date, project value, type of work, address, local area, description, applicant and contractor. US$3.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/vancouver-building-permits?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Get leads from new building permits in Vancouver](https://apify.com/a3eautomatehub/vancouver-building-permits/examples/vancouver-new-building-permits?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Track demolition permits in Vancouver](https://apify.com/a3eautomatehub/vancouver-building-permits/examples/vancouver-demolition-permits?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find Vancouver construction projects over $1 million](https://apify.com/a3eautomatehub/vancouver-building-permits/examples/vancouver-projects-over-1-million?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "typesOfWork": [
    "New Building"
  ],
  "minProjectValue": 1000000,
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/vancouver-building-permits --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~vancouver-building-permits/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"typesOfWork": ["New Building"], "minProjectValue": 1000000, "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "permitNumber": "BP-2025-03414",
  "appliedDate": "2025-07-30",
  "issueDate": "2026-12-21",
  "daysToIssue": 509,
  "projectValue": 1738200,
  "typeOfWork": "New Building",
  "permitCategory": null,
  "address": "336 E 43RD AVENUE, Vancouver, BC V5W 1T3",
  "localArea": "Sunset",
  "description": "High Density Housing / Commercial - New Building - To construct a Multiple Dwelling \"Multiplex\" with a three-storey four-unit Bldg 1 and two-storey one-unit...",
  "propertyUse": [
    "Dwelling Uses"
  ],
  "specificUseCategory": [
    "Multiple Dwelling"
  ],
  "applicant": "(in your results)",
  "applicantAddress": "(in your results)",
  "buildingContractor": "Kensington Homes Ltd",
  "buildingContractorAddress": null,
  "latitude": 49.2308683,
  "longitude": -123.0987264,
  "sourceUrl": "https://opendata.vancouver.ca/explore/dataset/issued-building-permits/"
}
```

[All examples](../../README.md)
