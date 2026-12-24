# Toronto DineSafe Inspections: Python and curl example

Food premises inspection results, infractions, severity, fines, address and coordinates. US$2.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/toronto-dinesafe-inspections?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [List Toronto restaurants closed by health inspectors](https://apify.com/a3eautomatehub/toronto-dinesafe-inspections/examples/toronto-restaurants-closed-by-health-inspectors?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find DineSafe conditional passes in downtown Toronto](https://apify.com/a3eautomatehub/toronto-dinesafe-inspections/examples/dinesafe-conditional-pass-downtown-toronto?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "inspectionStatuses": [
    "Pass"
  ],
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/toronto-dinesafe-inspections --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~toronto-dinesafe-inspections/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"inspectionStatuses": ["Pass"], "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "establishmentId": "001Vo00002Ho2IMIAZ",
  "legacyEstablishmentId": null,
  "establishmentName": "A & W CANADA",
  "address": "642 Church St M4Y 2G3",
  "postalCode": "M4Y 2G3",
  "phone": "(in your results)",
  "inspectionDate": "2026-12-23",
  "inspectionStatus": "Pass",
  "observation": "No infractions were observed under the Food Premises Regulation during an inspection.",
  "infraction": null,
  "deficiency": null,
  "severity": null,
  "outcome": null,
  "outcomeDate": null,
  "amountFined": null,
  "latitude": 43.669976695,
  "longitude": -79.3829738,
  "sourceUrl": "https://open.toronto.ca/dataset/dinesafe/"
}
```

[All examples](../../README.md)
