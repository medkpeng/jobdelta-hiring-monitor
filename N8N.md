# Track salary changes without closing the wrong jobs

An employer removes the salary range from a posting. Your pay-filtered feed drops it. Should your job board archive it? **Keep the listing and remove it only from the pay-filtered view.** This n8n workflow distinguishes that case from a listing missing on repeated checks.

## Try three examples for free

1. Download [jobdelta-n8n.json](./jobdelta-n8n.json). In the n8n editor, choose **Import from File** from the workflow menu. Use a version supporting HTTP Request 4.4 and the JavaScript Code node.
2. Select **Execute workflow**. The manual trigger connects only to fictional data. The paid request is disconnected from the trigger and disabled. No credentials, external requests or Apify charges are involved in this demo.
3. Open **Classify listing changes**. It returns three separate n8n items.

| Sample listing | What changed | `kind` | `route` | Listed now |
| --- | --- | --- | --- | --- |
| Platform Engineer | £80k–£105k became £85k–£110k | `updated` | `upsert` | Yes |
| Data Analyst | Pay range disappeared | `exited` | `left_filter` | Yes |
| Product Designer | Missing on repeated checks | `removed` | `absent` | No |

## Connect a real company

[JobDelta on Apify](https://apify.com/pppdk/jobdelta-ats-jobs-scraper) charges **$0.012 per successfully checked company board**. This includes the first check, quiet baselines, zero matches and unchanged runs. Failed and budget-skipped boards incur no board charge. There is no per-row fee. This template limits each execution to one board and sets the Apify charge cap to $0.012. Thirty successful checks cost $0.36 in Actor fees. Your n8n hosting or plan is separate.

1. In **Choose one board**, replace `ashby:linear` with your board ID if needed. The supported prefixes are `ashby:`, `greenhouse:`, `lever:` and `lever-eu:`. For example, `https://jobs.ashbyhq.com/linear` becomes `ashby:linear`. The template takes one ID. The default `salaryOnly = true` tracks listings with pay data.
2. Choose a fresh `monitorKey`. Reuse the same Apify account, board, key and filters on later checks. A new combination starts its own baseline. Run one check at a time.
3. In **Check via Apify (paid)**, select **Generic Credential Type → Header Auth**. Create a credential with the name field set to `Authorization` and the value field set to `Bearer`, one space, then your private Apify API token. Store it only in the n8n credential. Where available, restrict allowed domains to `api.apify.com`. Keep the fixed HTTPS URL, disabled redirects and full JSON response.
4. Remove the wire from **Run one check** to **Three fictional changes**. Connect **Run one check** to **Choose one board** instead. Enable the paid HTTP node. Each manual execution now requests a live check. There is no schedule, automatic retry or outbound message.
5. Execute once to establish the baseline. By default every current match is marked `new`, regardless of its original posting date. Set `emitInitial = false` **before the first live run** for a quiet baseline. Subsequent runs return changes since the preceding successful check.

## Connect the output

Before writing to a production system, require `$json.source === 'live'` and `$json.isEvent === true`. Add a Switch node on `{{ $json.route }}`.

| Route | Event kinds | Suggested action |
| --- | --- | --- |
| `upsert` | `new`, `entered`, `updated`, `reopened` | Insert or update by `listingKey`. An existing job can enter the filter or return after removal. |
| `left_filter` | `exited` | Keep the job, hide it from this filtered view. |
| `absent` | `removed` | Flag the last known record for review. A missing posting does not establish that the company hired someone. |
| `no_events` | None | Skip writes and alerts. The control item has `isEvent: false`. |

The Actor normally waits for two consecutive successful checks showing a missing listing. It requires three while at least half of a previously active set of ten or more listings is missing. An empty dataset can also reflect a pending removal, quiet baseline or budget skip. For details inspect the run’s **SUMMARY** in Apify’s default key-value store.

Keep `eventId` in your destination to deduplicate replayed events within a monitor. The workflow collapses identical events in a single response. `listingKey` combines board and job ID. Use `changedFields`, `previousSalary`, `salary` and `lastSeenAt` for alerts. Treat employer-supplied values as untrusted text and prevent spreadsheet formula execution.

If the request times out or a downstream write fails, inspect the original run and dataset in Apify before rerunning. A completed check may already have incurred a charge and advanced the monitor. Another run may miss the events you need to recover.

[Importing workflows](https://docs.n8n.io/workflows/export-import/) · [n8n HTTP settings](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Header Auth](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Apify synchronous dataset API](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post)
