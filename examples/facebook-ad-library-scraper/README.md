# Facebook (Meta) Ad Library Scraper: Python and curl example

Ad copy, headlines, images, videos, landing pages, CTAs, platforms and days running for every ad. US$0.50 per 1,000 results.

**[Run it on Apify](https://apify.com/a3eautomatehub/facebook-ad-library-scraper?utm_source=github&utm_medium=readme&utm_campaign=examples)**

Guide: [step-by-step walkthrough](https://a3eecosystem.com/blog/export-meta-ad-library-ads?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Ready-made setups

Open one, press start, then change the filters:

- [Export US political ads with spend and impressions](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/us-political-ads-spend-and-impressions?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find long-running Facebook video ads in your niche](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/long-running-video-ads-by-niche?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [See every Facebook ad a competitor is running](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/competitor-facebook-ads?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Get Facebook Ad Library videos in bulk](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/facebook-ad-library-video-downloader?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find dropshipping product ads on Facebook](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/dropshipping-product-ads?utm_source=github&utm_medium=readme&utm_campaign=examples)
- [Find local businesses running Facebook ads](https://apify.com/a3eautomatehub/facebook-ad-library-scraper/examples/local-businesses-running-facebook-ads?utm_source=github&utm_medium=readme&utm_campaign=examples)

## Input

```json
{
  "searchTerms": [
    "protein powder"
  ],
  "country": "US",
  "activeStatus": "active",
  "maxAdsPerSearch": 20,
  "maxItems": 20
}
```

## Python

```bash
python run_actor.py examples/facebook-ad-library-scraper --csv results.csv
```

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/a3eautomatehub~facebook-ad-library-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"searchTerms": ["protein powder"], "country": "US", "activeStatus": "active", "maxAdsPerSearch": 20, "maxItems": 20}'
```

## Sample result

One row from a live run:

```json
{
  "adArchiveId": "3017969841876287",
  "adLibraryUrl": "https://www.facebook.com/ads/library/?id=3017969841876287",
  "pageId": "369288959794283",
  "pageName": "Instacart",
  "pageUrl": "https://www.facebook.com/Instacart/",
  "pageLikes": 485484,
  "pageCategories": [
    "Food Service"
  ],
  "pageProfilePictureUrl": "https://scontent.fagc1-2.fna.fbcdn.net/v/t39.35426-6/843240586_4716734368549658_3655252403274306226_n.jpg?stp=dst-jpg_s60x60_tt6&_nc_cat=102&_nc_map=urlgen_b...",
  "isActive": true,
  "startDate": "2026-10-13",
  "endDate": null,
  "daysRunning": 72,
  "platforms": [
    "facebook",
    "instagram",
    "whatsapp",
    "threads"
  ],
  "displayFormat": "DCO",
  "adText": "Shop Just Ingredients from your favorite stores—all in one place, delivered in as fast as 30 minutes. Terms apply. Sponsored.",
  "headline": "Order Just Ingredients on Instacart",
  "linkDescription": "Same-day delivery.",
  "ctaText": "Shop now",
  "ctaType": "SHOP_NOW",
  "landingPageUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
  "displayLink": "instacart.com",
  "imageUrls": [
    "https://scontent.fagc1-2.fna.fbcdn.net/v/t39.35426-6/842143273_2367352074063530_6927986389630778822_n.jpg?_nc_cat=109&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
    "https://scontent.fagc1-2.fna.fbcdn.net/v/t39.35426-6/841248983_1616661970189637_7492291744330552547_n.jpg?_nc_cat=109&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
    "https://scontent.fagc1-1.fna.fbcdn.net/v/t39.35426-6/841533132_1625812009134664_8845626069167399277_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
    "https://scontent.fagc1-1.fna.fbcdn.net/v/t39.35426-6/841533132_1625812009134664_8845626069167399277_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s..."
  ],
  "videoUrls": [],
  "videoPreviewImageUrls": [],
  "cards": [
    {
      "title": "Order Just Ingredients on Instacart",
      "body": "Shop Just Ingredients from your favorite stores—all in one place, delivered in as fast as 30 minutes. Terms apply. Sponsored.",
      "linkUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
      "ctaText": "Shop Now",
      "imageUrl": "https://scontent.fagc1-2.fna.fbcdn.net/v/t39.35426-6/842143273_2367352074063530_6927986389630778822_n.jpg?_nc_cat=109&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
      "videoUrl": null
    },
    {
      "title": "Order Just Ingredients on Instacart",
      "body": "Shop Just Ingredients from your favorite stores—all in one place, delivered in as fast as 30 minutes. Terms apply. Sponsored.",
      "linkUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
      "ctaText": "Shop Now",
      "imageUrl": "https://scontent.fagc1-2.fna.fbcdn.net/v/t39.35426-6/841248983_1616661970189637_7492291744330552547_n.jpg?_nc_cat=109&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
      "videoUrl": null
    },
    {
      "title": "Order Just Ingredients on Instacart",
      "body": "Shop Just Ingredients from your favorite stores—all in one place, delivered in as fast as 30 minutes. Terms apply. Sponsored.",
      "linkUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
      "ctaText": "Shop Now",
      "imageUrl": "https://scontent.fagc1-1.fna.fbcdn.net/v/t39.35426-6/841533132_1625812009134664_8845626069167399277_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
      "videoUrl": null
    },
    {
      "title": "Order Just Ingredients on Instacart",
      "body": "Shop Just Ingredients from your favorite stores—all in one place, delivered in as fast as 30 minutes. Terms apply. Sponsored.",
      "linkUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
      "ctaText": "Shop Now",
      "imageUrl": "https://scontent.fagc1-1.fna.fbcdn.net/v/t39.35426-6/841533132_1625812009134664_8845626069167399277_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
      "videoUrl": null
    }
  ],
  "versionCount": 2,
  "categories": [
    "UNKNOWN"
  ],
  "isPoliticalOrIssueAd": false,
  "spend": null,
  "currency": null,
  "impressions": null,
  "reachEstimate": null,
  "disclaimer": null,
  "targetedCountries": [],
  "searchQuery": "protein powder",
  "searchUrl": "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=all&q=protein+powder&search_type=keyword_unordered&is_targeted_c...",
  "scrapedAt": "2026-12-24T10:17:11.419Z"
}
```

[All examples](../../README.md)
