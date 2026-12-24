# Canada Federal Contracts: Python and curl example

Contracts over $10,000: vendor, value, department, description, procurement method and number of bids. US$2.50 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canada-federal-contracts?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [See Canadian federal software contracts over $100,000](https://apify.com/a3eautomatehub/canada-federal-contracts/examples/federal-software-contracts-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Track National Defence contracts in Canada](https://apify.com/a3eautomatehub/canada-federal-contracts/examples/national-defence-contracts-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [See what a vendor sells to the Canadian government](https://apify.com/a3eautomatehub/canada-federal-contracts/examples/vendor-federal-contracts-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "keywords": [
    "software"
  ],
  "minValue": 100000,
  "dateFrom": "2026-01-01",
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canada-federal-contracts --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canada-federal-contracts/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"keywords": ["software"], "minValue": 100000, "dateFrom": "2026-01-01", "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "referenceNumber": "C-2026-2027-Q3-00300",
  "procurementId": "PO00002230",
  "vendorName": "MICROSOFT CANADA INC",
  "vendorPostalCode": "M5W",
  "vendorCountry": "CA",
  "department": "Canadian Centre for Occupational Health and Safety",
  "departmentCode": "ccohs-cchst",
  "buyerName": "Anne Tennier",
  "contractDate": "2026-11-10",
  "contractPeriodStart": "2026-10-01",
  "deliveryDate": "2031-03-31",
  "contractValue": 121751.85,
  "originalValue": 121751.85,
  "amendmentValue": null,
  "description": "License/Maintenance fees for client software related to Distributed Computing Environment",
  "comments": "Copilot Licenses (110) - 4.5 years - Term: October 01, 2026 to March 31, 2031",
  "additionalComments": null,
  "commodityType": "Services",
  "commodityCode": "7030",
  "economicObjectCode": "0582",
  "solicitationProcedure": "Competitive - Selective Tendering",
  "numberOfBids": null,
  "instrumentType": "Standing Offer or Supply Arrangement Agreement",
  "standingOfferNumber": "700433063",
  "tradeAgreementCode": "XX",
  "indigenousBusiness": "NA",
  "formerPublicServant": "N",
  "reportingPeriod": "2026-2027-Q3",
  "sourceUrl": "https://search.open.canada.ca/contracts/record/ccohs-cchst,C-2026-2027-Q3-00300"
}
```

[All examples](../../README.md)
