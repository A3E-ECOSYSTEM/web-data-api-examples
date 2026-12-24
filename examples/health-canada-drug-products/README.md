# Health Canada Drug Product Database: Python and curl example

Status, ingredients and strengths, dosage form, route, schedule, ATC class and packaging by brand, DIN or ingredient. US$3.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/health-canada-drug-products?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Look up Canadian drug details by DIN in bulk](https://apify.com/a3eautomatehub/health-canada-drug-products/examples/din-lookup-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [List every semaglutide product approved in Canada](https://apify.com/a3eautomatehub/health-canada-drug-products/examples/semaglutide-products-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find generic versions of a drug sold in Canada](https://apify.com/a3eautomatehub/health-canada-drug-products/examples/generic-drug-versions-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "activeIngredients": [
    "semaglutide"
  ],
  "marketedOnly": true,
  "maxItems": 5
}
```

## Python

```bash
python run_actor.py examples/health-canada-drug-products --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~health-canada-drug-products/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"activeIngredients": ["semaglutide"], "marketedOnly": true, "maxItems": 5}'
```

## Sample result

One row from a live run:

```json
{
  "drugCode": 107018,
  "din": "02567806",
  "brandName": "SEMAGLUTIDE INJECTION",
  "descriptor": "DISPENSES 0.25 MG OR 0.5 MG DOSES. MULTIDOSE PREFILLED PEN",
  "productClass": "Human",
  "companyName": "DR REDDY'S LABORATORIES LTD",
  "numberOfActiveIngredients": 1,
  "lastUpdated": "2026-08-13",
  "sourceUrl": "https://health-products.canada.ca/dpd-bdpp/info?lang=eng&code=107018",
  "status": "Marketed",
  "statusDate": "2026-05-06",
  "originalMarketDate": "2026-05-06",
  "activeIngredients": [
    {
      "name": "SEMAGLUTIDE",
      "strength": "1.34",
      "strengthUnit": "MG",
      "perDosageValue": null,
      "perDosageUnit": "ML"
    }
  ],
  "dosageForms": [
    "Solution"
  ],
  "routes": [
    "Subcutaneous"
  ],
  "schedules": [
    "PRESCRIPTION"
  ],
  "atcCode": "A10BJ06",
  "atcDescription": "SEMAGLUTIDE",
  "packaging": []
}
```

[All examples](../../README.md)
