# Canada Recalls and Safety Alerts: Python and curl example

Vehicle, food, consumer product, medical device and health product recalls in one dataset. US$1.50 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canada-recalls-alerts?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Find Canadian food recalls for undeclared allergens](https://apify.com/a3eautomatehub/canada-recalls-alerts/examples/canada-food-allergen-recalls?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Track Canadian vehicle recalls by make](https://apify.com/a3eautomatehub/canada-recalls-alerts/examples/canada-vehicle-recalls-by-make?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Monitor Health Canada medical device recalls](https://apify.com/a3eautomatehub/canada-recalls-alerts/examples/health-canada-medical-device-recalls?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Check children's product recalls in Canada](https://apify.com/a3eautomatehub/canada-recalls-alerts/examples/canada-children-product-recalls?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "recallTypes": [
    "food"
  ],
  "keywords": [
    "undeclared milk"
  ],
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canada-recalls-alerts --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canada-recalls-alerts/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"recallTypes": ["food"], "keywords": ["undeclared milk"], "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "recallId": "83137",
  "title": "État Végétal brand Our Arancinis – Dried Tomatoes and Basil recalled due to undeclared milk",
  "product": "Our Arancinis – Dried Tomatoes and Basil",
  "issue": "Milk",
  "category": "Grain products",
  "recallType": "food",
  "recallClass": "Class 1",
  "agency": "Canadian Food Inspection Agency",
  "whatYouShouldDo": "Check to see if you have recalled products. Do not consume recalled products to which you are allergic or sensitive as they may cause a serious or life-threa...",
  "lastUpdated": "2026-12-18",
  "archived": false,
  "url": "https://recalls-rappels.canada.ca/en/alert-recall/etat-vegetal-brand-our-arancinis-dried-tomatoes-and-basil-recalled-due-undeclared-milk"
}
```

[All examples](../../README.md)
