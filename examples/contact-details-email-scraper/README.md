# Website Email and Contact Scraper: Python and curl example

Emails, phone numbers and social profiles, one row per website. US$2.00 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/contact-details-email-scraper?utm_source=github&utm_medium=readme&utm_campaign=examples)**

Guide: [step-by-step walkthrough](https://a3eecosystem.com/blog/get-emails-and-phone-numbers-from-company-websites?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Ready-made setups

Open one, press start, then change the filters:

- [Get emails and phone numbers for a list of companies](https://apify.com/a3eautomatehub/contact-details-email-scraper/examples/emails-and-phones-from-company-websites?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Extract email addresses from website URLs](https://apify.com/a3eautomatehub/contact-details-email-scraper/examples/email-extractor-from-website-url?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find social media profiles from company websites](https://apify.com/a3eautomatehub/contact-details-email-scraper/examples/social-media-links-from-websites?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Get phone numbers from local business websites](https://apify.com/a3eautomatehub/contact-details-email-scraper/examples/phone-numbers-from-business-websites?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "websites": [
    "https://www.sweetgreen.com",
    "https://apify.com"
  ],
  "maxPagesPerSite": 5
}
```

## Python

```bash
python run_actor.py examples/contact-details-email-scraper --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~contact-details-email-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"websites": ["https://www.sweetgreen.com", "https://apify.com"], "maxPagesPerSite": 5}'
```

## Sample result

One row from a live run:

```json
{
  "inputUrl": "https://apify.com/",
  "website": "https://apify.com/",
  "domain": "apify.com",
  "companyName": "Apify",
  "pageTitle": "Apify: Marketplace of ready-to-run tools for AI",
  "description": "Thousands of tools to automate your business. Get real-time web data, track competitors, generate leads, and integrate your apps and AI agents.",
  "emails": [
    "support@apify.com",
    "outreach@apify.com",
    "events@apify.com",
    "hello@apify.com"
  ],
  "primaryEmail": "support@apify.com",
  "phones": [],
  "primaryPhone": null,
  "facebook": [],
  "instagram": [],
  "linkedin": [
    "http://linkedin.com/company/apify",
    "https://www.linkedin.com/company/apify"
  ],
  "twitter": [
    "https://x.com/apify"
  ],
  "youtube": [],
  "tiktok": [
    "https://www.tiktok.com/@apifytech",
    "https://www.tiktok.com/@apifyoffice"
  ],
  "pinterest": [],
  "github": [
    "https://github.com/apify"
  ],
  "threads": [],
  "whatsapp": [],
  "telegram": [],
  "discord": [
    "https://discord.com/invite/jyEM2PRvMU",
    "https://discord.gg/w3e2v7rWDw"
  ],
  "yelp": [],
  "contactPageUrl": "https://apify.com/contact",
  "emailSources": [
    {
      "email": "support@apify.com",
      "foundOn": "https://apify.com/"
    },
    {
      "email": "outreach@apify.com",
      "foundOn": "https://apify.com/contact"
    },
    {
      "email": "events@apify.com",
      "foundOn": "https://apify.com/contact"
    },
    {
      "email": "hello@apify.com",
      "foundOn": "https://apify.com/contact"
    }
  ],
  "pagesCrawled": 5,
  "scrapedAt": "2026-12-24T10:21:39.497Z"
}
```

[All examples](../../README.md)
