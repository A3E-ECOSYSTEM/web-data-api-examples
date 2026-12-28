# Save every transcript of a YouTube playlist or channel to an n8n Data table

Paste a playlist link, a channel link or an @handle into a form. The workflow fetches the full transcript of every video with the [YouTube Transcript Scraper](https://apify.com/a3eautomatehub/youtube-transcript-scraper?utm_source=github&utm_medium=readme&utm_campaign=n8n) and stores one row per video in an n8n Data table, ready for search, AI agents, RAG or export.

![Workflow](workflow.png)

## What it does

1. **Form**: playlist or channel link, how many videos (1 to 500) and an optional language code (`en`, `es`, `de`...).
2. **Check link and settings**: a wrong link, count or language code gets a clear "what to fix" page and nothing runs.
3. **Create table**: makes the `YouTube transcripts` data table on the first run and reuses it after that.
4. **Fetch transcripts with Apify**: the Actor walks the playlist or channel and returns each video's transcript.
5. **Shape rows**: videoId, title, channel, URL, playlist title and position, language, auto-generated flag, duration, word count, transcript, saved time.
6. **Save or update by videoId**: running the same playlist again refreshes rows and adds only new videos.
7. **Result page**: how many transcripts were saved, total words and the video titles. If no video has captions, the form says so.

## Setup (about 3 minutes)

1. Import [workflow.json](workflow.json) in n8n: Workflows > Import from file.
2. Install the **Apify** node (`@apify/n8n-nodes-apify`, verified; tested with 0.10.2). On n8n Cloud search "Apify" in the nodes panel; self-hosted, see [installing community nodes](https://docs.n8n.io/integrations/community-nodes/installation/).
3. Add an **Apify API** credential on the "Fetch transcripts with Apify" node: [create a token](https://console.apify.com/settings/integrations). A free Apify account works.
4. Activate the workflow and open the form's Production URL.

## Tested

n8n 2.14.2 (self-hosted) with `@apify/n8n-nodes-apify` 0.10.2, on 2026-12-28:

| Case | Result |
|---|---|
| Playlist, 3 videos | 3 rows saved, about 12 s |
| Same playlist again | still 3 rows (updated, not duplicated) |
| Same playlist, 5 videos | 5 rows, the 2 new videos added |
| Channel `@TED`, language `es` | Spanish transcript saved |
| Video link instead of a playlist | "what to fix" page, nothing run |
| Maximum videos 900 | "what to fix" page, nothing run |
| Language with no captions | "No transcripts found" page |

## Cost

The Actor charges per transcript saved: US$1.50 per 1,000 on the Apify free plan, less on paid plans. Videos without captions cost nothing.

## Customize

- SRT or VTT subtitle files: set `includeSrt` / `includeVtt` to `true` in **Check link and build Actor input** and add matching columns.
- Send rows to Google Sheets, Notion or a vector store by swapping the Data table node.

[All examples](../../README.md)
