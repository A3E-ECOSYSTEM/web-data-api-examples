# LMIA Approved Employers: Python and curl example

Employers with a positive LMIA by quarter: address, province, program stream, NOC code and positions. US$3.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canada-lmia-employers?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Find Canadian farms with LMIA approval](https://apify.com/a3eautomatehub/canada-lmia-employers/examples/lmia-farm-employers-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find employers with LMIA approval for truck drivers](https://apify.com/a3eautomatehub/canada-lmia-employers/examples/lmia-truck-driver-employers-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [List Global Talent Stream employers in Canada](https://apify.com/a3eautomatehub/canada-lmia-employers/examples/global-talent-stream-employers-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find restaurants with LMIA approval for cooks](https://apify.com/a3eautomatehub/canada-lmia-employers/examples/lmia-restaurant-employers-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "quarters": 4,
  "provinces": [
    "ON",
    "BC"
  ],
  "nocCodes": [
    "73300"
  ],
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canada-lmia-employers --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canada-lmia-employers/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"quarters": 4, "provinces": ["ON", "BC"], "nocCodes": ["73300"], "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "quarter": "2026Q2",
  "employer": "11844377 Canada Inc.",
  "address": "BRAMPTON, ON L6X 0Y6",
  "city": "BRAMPTON",
  "provinceCode": "ON",
  "province": "Ontario",
  "postalCode": "L6X 0Y6",
  "programStream": "High Wage",
  "occupation": "73300-Transport truck drivers",
  "nocCode": "73300",
  "nocTitle": "Transport truck drivers",
  "incorporateStatus": "Unknown",
  "approvedLmias": 1,
  "approvedPositions": 1,
  "sourceUrl": "https://open.canada.ca/data/dataset/90fed587-1364-4f33-a9ee-208181dc0b97/resource/2b94f80d-fa27-4d2e-9b90-6f67fe69bf50/download/tfwp_2026q2_pos_en.xlsx"
}
```

[All examples](../../README.md)
