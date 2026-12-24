# CanadaBuys Tender Notices: Python and curl example

Open federal tenders with closing dates, categories, regions, codes, buyer contacts and document links. US$4.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canadabuys-tender-notices?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Find open IT and software tenders in Canada](https://apify.com/a3eautomatehub/canadabuys-tender-notices/examples/open-it-software-tenders-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find open construction tenders in Canada](https://apify.com/a3eautomatehub/canadabuys-tender-notices/examples/open-construction-tenders-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find government service contracts open in Ontario](https://apify.com/a3eautomatehub/canadabuys-tender-notices/examples/ontario-government-service-contracts?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "keywords": [
    "software",
    "cloud"
  ],
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canadabuys-tender-notices --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canadabuys-tender-notices/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"keywords": ["software", "cloud"], "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "title": "2026-0070 - RP - Microsoft Dynamics 365 Business Central",
  "referenceNumber": "cb-248-80940319",
  "solicitationNumber": "2026-0070 - RP",
  "amendmentNumber": "000",
  "status": "Open",
  "publicationDate": "2026-12-22",
  "closingDate": "2027-01-31T15:00:00",
  "amendmentDate": null,
  "expectedContractStart": "2027-02-28",
  "expectedContractEnd": "2028-02-28",
  "procurementCategories": [
    "Services"
  ],
  "noticeType": "Request for Proposal",
  "procurementMethod": "Competitive - Open bidding",
  "selectionCriteria": null,
  "limitedTenderingReason": null,
  "tradeAgreements": [
    "Canadian Free Trade Agreement (CFTA)"
  ],
  "gsinCodes": [],
  "gsinDescription": null,
  "unspscCodes": [
    "81111500"
  ],
  "unspscDescription": "Software or hardware engineering",
  "regionsOfDelivery": [
    "Northwest Territories",
    "Nunavut Territory"
  ],
  "regionsOfOpportunity": [],
  "contractingEntity": "Workers Safety and Compensation Commission (WSCC)",
  "contractingEntityAddress": "Centre Square Tower, 5th Floor 5022 49 Street Box 8888",
  "contractingEntityCity": "Yellowknife",
  "contractingEntityProvince": "NT",
  "contractingEntityPostalCode": "X1A 2R3",
  "endUserEntities": [],
  "contactName": "(in your results)",
  "contactEmail": "(in your results)",
  "contactPhone": "(in your results)",
  "noticeUrl": null,
  "attachments": [
    "https://canadabuys.canada.ca/sites/default/files/webform/tender_notice/117822/2026-0070---rp---business-central.pdf"
  ],
  "description": "The Workers’ Safety and Compensation Commission (WSCC) of the Northwest Territories and Nunavut seeks proposals from qualified proponents to implement Micros..."
}
```

[All examples](../../README.md)
