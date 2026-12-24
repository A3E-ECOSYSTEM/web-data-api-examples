# Canada Grants and Contributions: Python and curl example

Recipient, amount, program, department, location, dates and description of federal funding. US$2.50 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/canada-grants-contributions?utm_source=github&utm_medium=readme&utm_campaign=examples)**

## Ready-made setups

Open one, press start, then change the filters:

- [Find companies funded by the Canadian government](https://apify.com/a3eautomatehub/canada-grants-contributions/examples/companies-funded-by-canadian-government?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Track Canadian government funding for AI projects](https://apify.com/a3eautomatehub/canada-grants-contributions/examples/ai-grants-canada?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find Ontario non-profits with federal funding](https://apify.com/a3eautomatehub/canada-grants-contributions/examples/ontario-nonprofit-federal-funding?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "provinces": [
    "ON"
  ],
  "recipientTypes": [
    "F"
  ],
  "minValue": 50000,
  "maxItems": 10
}
```

## Python

```bash
python run_actor.py examples/canada-grants-contributions --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~canada-grants-contributions/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"provinces": ["ON"], "recipientTypes": ["F"], "minValue": 50000, "maxItems": 10}'
```

## Sample result

One row from a live run:

```json
{
  "referenceNumber": "172-2025-2026-Q2-1034675",
  "amendmentNumber": "0",
  "agreementType": "Contribution",
  "recipientLegalName": "Mediphage Bioceuticals, Inc.",
  "recipientOperatingName": "Mediphage Bioceuticals, Inc.",
  "recipientType": "For-profit organization",
  "recipientBusinessNumber": "788308328",
  "researchOrganization": null,
  "recipientCity": "Toronto",
  "recipientProvince": "ON",
  "recipientPostalCode": "M5G 0B7",
  "recipientCountry": "CA",
  "federalRiding": "University--Rosedale",
  "program": "Industrial Research Assistance Program – Contributions to Firms",
  "programPurpose": "The purpose of IRAP Contributions to Firms is to support research, development, adoption and/or adaptation of innovative or technology-driven new or improved...",
  "agreementTitle": "UK Biomanufacturing - 10143578 - NPmsDNA2024 - Development of in vivo targeted non-viral gene therapies",
  "agreementValue": 63380,
  "agreementStartDate": "2027-01-01",
  "agreementEndDate": "2027-03-26",
  "description": "As part of the international consortium project “UK Biomanufacturing - 10143578 - NPmsDNA2024 - Development of in vivo targeted non-viral gene therapies”, th...",
  "expectedResults": "The purpose of IRAP Contributions to Firms is to support research, development, adoption and/or adaptation of innovative or technology-driven new or improved...",
  "naicsCode": "54171",
  "department": "National Research Council Canada",
  "departmentCode": "nrc-cnrc",
  "sourceUrl": "https://search.open.canada.ca/grants/?search_text=172-2025-2026-Q2-1034675"
}
```

[All examples](../../README.md)
