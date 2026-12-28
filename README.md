# Web data API examples: YouTube transcripts, Meta ads, website emails and Canadian open data

Working Python and curl examples for 13 ready-to-run [Apify](https://apify.com) Actors by **A3E Ecosystem Inc.** Send a small JSON input, get clean rows back as JSON or CSV. Pay per result, no subscription.

## Quick start

```bash
git clone https://github.com/A3E-ECOSYSTEM/web-data-api-examples.git
cd web-data-api-examples
export APIFY_TOKEN=apify_api_...   # Apify Console > Settings > API & Integrations
python run_actor.py examples/youtube-transcript-scraper --csv transcripts.csv
```

## Video, ads and lead data

| Actor | What you get | Price | Example |
|---|---|---|---|
| [YouTube Transcript Scraper](https://apify.com/a3eautomatehub/youtube-transcript-scraper?utm_source=github&utm_medium=readme&utm_campaign=examples) | Full transcripts, timestamps and SRT or VTT subtitles for videos, Shorts, playlists and whole channels | US$1.50 per 1,000 results | [code](examples/youtube-transcript-scraper) |
| [Facebook (Meta) Ad Library Scraper](https://apify.com/a3eautomatehub/facebook-ad-library-scraper?utm_source=github&utm_medium=readme&utm_campaign=examples) | Ad copy, headlines, images, videos, landing pages, CTAs, platforms and days running for every ad | US$0.50 per 1,000 results | [code](examples/facebook-ad-library-scraper) |
| [Website Email and Contact Scraper](https://apify.com/a3eautomatehub/contact-details-email-scraper?utm_source=github&utm_medium=readme&utm_campaign=examples) | Emails, phone numbers and social profiles, one row per website | US$2.00 per 1,000 results | [code](examples/contact-details-email-scraper) |

## Canadian government and public data

| Actor | What you get | Price | Example |
|---|---|---|---|
| [CanadaBuys Tender Notices](https://apify.com/a3eautomatehub/canadabuys-tender-notices?utm_source=github&utm_medium=readme&utm_campaign=examples) | Open federal tenders with closing dates, categories, regions, codes, buyer contacts and document links | US$4.00 per 1,000 results | [code](examples/canadabuys-tender-notices) |
| [Canada Federal Contracts](https://apify.com/a3eautomatehub/canada-federal-contracts?utm_source=github&utm_medium=readme&utm_campaign=examples) | Contracts over $10,000: vendor, value, department, description, procurement method and number of bids | US$2.50 per 1,000 results | [code](examples/canada-federal-contracts) |
| [Canada Grants and Contributions](https://apify.com/a3eautomatehub/canada-grants-contributions?utm_source=github&utm_medium=readme&utm_campaign=examples) | Recipient, amount, program, department, location, dates and description of federal funding | US$2.50 per 1,000 results | [code](examples/canada-grants-contributions) |
| [LMIA Approved Employers](https://apify.com/a3eautomatehub/canada-lmia-employers?utm_source=github&utm_medium=readme&utm_campaign=examples) | Employers with a positive LMIA by quarter: address, province, program stream, NOC code and positions | US$3.00 per 1,000 results | [code](examples/canada-lmia-employers) |
| [Canada Recalls and Safety Alerts](https://apify.com/a3eautomatehub/canada-recalls-alerts?utm_source=github&utm_medium=readme&utm_campaign=examples) | Vehicle, food, consumer product, medical device and health product recalls in one dataset | US$1.50 per 1,000 results | [code](examples/canada-recalls-alerts) |
| [Health Canada Drug Product Database](https://apify.com/a3eautomatehub/health-canada-drug-products?utm_source=github&utm_medium=readme&utm_campaign=examples) | Status, ingredients and strengths, dosage form, route, schedule, ATC class and packaging by brand, DIN or ingredient | US$3.00 per 1,000 results | [code](examples/health-canada-drug-products) |
| [Medical Device Licences (MDALL)](https://apify.com/a3eautomatehub/canada-medical-device-licences?utm_source=github&utm_medium=readme&utm_campaign=examples) | Licence number, risk class, status, first licence date and manufacturer with address | US$3.00 per 1,000 results | [code](examples/canada-medical-device-licences) |

## City data

| Actor | What you get | Price | Example |
|---|---|---|---|
| [Toronto Building Permits](https://apify.com/a3eautomatehub/toronto-building-permits?utm_source=github&utm_medium=readme&utm_campaign=examples) | Permit type, work, status, address, dates, construction cost, new dwelling units and builder | US$3.00 per 1,000 results | [code](examples/toronto-building-permits) |
| [Vancouver Building Permits](https://apify.com/a3eautomatehub/vancouver-building-permits?utm_source=github&utm_medium=readme&utm_campaign=examples) | Issue date, project value, type of work, address, local area, description, applicant and contractor | US$3.00 per 1,000 results | [code](examples/vancouver-building-permits) |
| [Toronto DineSafe Inspections](https://apify.com/a3eautomatehub/toronto-dinesafe-inspections?utm_source=github&utm_medium=readme&utm_campaign=examples) | Food premises inspection results, infractions, severity, fines, address and coordinates | US$2.00 per 1,000 results | [code](examples/toronto-dinesafe-inspections) |

## Use it from an MCP client

Claude, Cursor, VS Code and other MCP clients can call these Actors as tools. Add the servers you want, then sign in with your Apify account when asked. They are listed in the [official MCP Registry](https://registry.modelcontextprotocol.io) under `com.a3eecosystem`.

```json
{
  "mcpServers": {
    "youtube-transcripts": {
      "url": "https://mcp.apify.com/?tools=a3eautomatehub/youtube-transcript-scraper"
    },
    "meta-ad-library": {
      "url": "https://mcp.apify.com/?tools=a3eautomatehub/facebook-ad-library-scraper"
    },
    "website-contacts": {
      "url": "https://mcp.apify.com/?tools=a3eautomatehub/contact-details-email-scraper"
    },
    "canada-open-data": {
      "url": "https://mcp.apify.com/?tools=a3eautomatehub/canada-federal-contracts,a3eautomatehub/canadabuys-tender-notices,a3eautomatehub/canada-grants-contributions,a3eautomatehub/canada-lmia-employers,a3eautomatehub/toronto-building-permits,a3eautomatehub/vancouver-building-permits,a3eautomatehub/toronto-dinesafe-inspections,a3eautomatehub/canada-recalls-alerts,a3eautomatehub/health-canada-drug-products,a3eautomatehub/canada-medical-device-licences"
    }
  }
}
```

## n8n workflows

Import the JSON into n8n (Workflows > Import from file), add your Apify credential and activate. Each workflow was run end to end before it was added.

- [Save every transcript of a YouTube playlist or channel to an n8n Data table](n8n/youtube-playlist-transcripts-to-data-table)

## Use it your way

- **Schedules:** run any Actor daily or weekly from Apify Console and receive only fresh results.
- **Integrations:** send results to Google Sheets, Slack, Zapier, Make or n8n from the Actor page.
- **Custom data pipelines:** need another source, a dashboard or a delivery into your own system? Write to info@a3eecosystem.com or see [a3eecosystem.com](https://a3eecosystem.com/?utm_source=github&utm_medium=readme&utm_campaign=examples).

(c) A3E Ecosystem Inc. Code in this repository is MIT licensed.
