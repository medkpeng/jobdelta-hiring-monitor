# Monitor Greenhouse, Lever and Ashby job boards

A job loses its salary range and vanishes from a pay-filtered feed. Should you remove the job from your site? Keep the listing, hide it from that filtered view and wait for evidence that the employer took it down.

This toolkit helps job board operators, recruiting teams and n8n builders handle that distinction. **The watchlist builder, hiring sample and workflow demo are free.** We make JobDelta, the optional paid Actor on Apify used for live checks.

[Build a watchlist](https://jobdelta.medkpeng.chatgpt.site/watchlist/?utm_source=github&utm_medium=readme&utm_campaign=hiring_monitor) · [Try the n8n workflow](N8N.md) · [Inspect 51 department counts](hiring-sample.csv)

## Start with four real boards

On 22 December 2026, Figma, Linear, Palantir and Ramp listed 680 postings in total. Sales accounted for 84 of 180 postings at Ramp and 47 of 152 at Figma. [See sources and extraction limits](SAMPLE.md). A posting can describe multiple openings, and a missing listing cannot confirm a hire.

**[Preview the four-board export on Apify](https://apify.com/pppdk/jobdelta-ats-jobs-scraper/examples/export-hiring-signals-by-department?utm_source=github&utm_medium=sample)**. Opening the example is free. Running all four boards successfully costs $0.048. Download the raw snapshot JSON and [summarize it by department](SAMPLE.md#repeat-the-analysis).

To prepare a new watchlist, open the [browser tool](https://jobdelta.medkpeng.chatgpt.site/watchlist/?utm_source=github&utm_medium=readme) or download [watchlist.html](https://raw.githubusercontent.com/medkpeng/jobdelta-hiring-monitor/main/watchlist.html) and open it locally. No install or sign-in required. Paste one official board URL or ID per line.

```text
https://job-boards.greenhouse.io/figma
https://jobs.ashbyhq.com/linear
lever:palantir
ashby:ramp
```

The tool keeps your list in the browser. It checks formats, flags duplicates and unsupported lines, preserves ID case and splits the result into inputs of up to 20 boards each. It needs known ATS links. It cannot discover a board from a corporate domain or confirm the board is live.

## See how job changes are classified

Download [jobdelta-n8n.json](jobdelta-n8n.json) and use **Import from File** in n8n. Select **Execute workflow**. The connected path uses fictional examples, with no credentials or HTTP calls. We imported and ran this path in n8n 2.50.18.

| Change | Event | How to use it |
| --- | --- | --- |
| Pay changed on a matching listing | `updated` | Update the saved pay range |
| A posting lost its pay data | `exited` | Hide it from the salary view, keep the job |
| A listing disappeared on repeated checks | `removed` | Flag it for review |

The [setup guide](N8N.md) explains how to opt into one live board, store credentials in n8n, and handle a run with no changes. The paid node is disabled and disconnected by default.

## Run a live check on Apify

1. For a one-time export, open the [Greenhouse CSV example](https://apify.com/pppdk/jobdelta-ats-jobs-scraper/examples/export-greenhouse-jobs-to-csv?utm_source=github&utm_medium=readme) and review the board before starting. For monitoring, copy a batch from the watchlist builder into the JSON input of [JobDelta](https://apify.com/pppdk/jobdelta-ats-jobs-scraper?utm_source=github&utm_medium=readme&utm_campaign=hiring_monitor).
2. Check the [price](https://apify.com/pppdk/jobdelta-ats-jobs-scraper/pricing) and set your charge limit in Apify. A successful board check costs $0.012 including a quiet baseline, zero matches or no changes. Failed and budget-skipped boards have no board fee.
3. Run batches sequentially. Generated monitor inputs save an initial baseline without emitting the existing jobs. Reuse the account, monitor name, boards and filters to see subsequent changes. The builder never schedules runs.

| Unique boards | Runs per pass | One pass | Daily for 30 days |
| ---: | ---: | ---: | ---: |
| 1 | 1 | $0.012 | $0.36 |
| 4 | 1 | $0.048 | $1.44 |
| 20 | 1 | $0.24 | $7.20 |
| 100 | 5 | $1.20 | $36.00 |
| 500 | 25 | $6.00 | $180.00 |

Estimates cover successful Actor checks only. Each board is limited to 2,000 postings or 24 MiB. Hosting and other services are separate. For a small pilot, run one board twice to verify your destination handles an empty change feed.

[Report a problem](https://github.com/medkpeng/jobdelta-hiring-monitor/issues) with a public example or fictional IDs. Keep private watchlists, run IDs and API tokens out of issues.
