# Medical Device Licences (MDALL): Python and curl example

Licence number, risk class, status, first licence date and manufacturer with address. US$3.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canada-medical-device-licences?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Find Class 3 and 4 medical device licences in Canada](https://apify.com/a3eautomatehub/canada-medical-device-licences/examples/class-3-4-medical-device-licences-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [See which glucose monitors are licensed in Canada](https://apify.com/a3eautomatehub/canada-medical-device-licences/examples/glucose-monitors-licensed-in-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "searchTerms": [
    "stent"
  ],
  "riskClasses": [
    "3",
    "4"
  ],
  "activeOnly": true,
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canada-medical-device-licences --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canada-medical-device-licences/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"searchTerms": ["stent"], "riskClasses": ["3", "4"], "activeOnly": true, "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "licenceNumber": 116636,
  "licenceName": "BEGRAFT STENT GRAFT SYSTEM",
  "licenceType": "Device Family",
  "riskClass": 4,
  "licenceStatus": "Active",
  "firstLicensedDate": "2026-11-20",
  "endDate": null,
  "companyId": 165576,
  "companyName": "BENTLEY INNOMED GMBH",
  "companyAddress": "Lotzenaecker 3",
  "companyCity": "Hechingen",
  "companyRegion": null,
  "companyPostalCode": "72379",
  "companyCountry": "DE",
  "matchedDevices": [
    {
      "deviceId": 1087937,
      "tradeName": "BEGRAFT STENT GRAFT SYSTEM",
      "firstLicensed": "2026-11-20",
      "endDate": null
    }
  ],
  "dataRefreshed": "2026-12-23",
  "sourceUrl": "https://health-products.canada.ca/mdall-limh/"
}
```

[All examples](../../README.md)
