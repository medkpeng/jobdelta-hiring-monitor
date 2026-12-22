# Hiring snapshot · 22 December 2026

At 18:07 UTC, four public boards listed **680 postings across 51 company and department groups**. JobDelta detected pay text in 277 postings. [Download the department breakdown](./hiring-sample.csv).

At Ramp, Sales accounted for 84 of 180 postings (47%), more than twice the Engineering count of 36. At Figma, Sales also had the most listings, but the share was smaller at 47 of 152 (31%). These counts describe listings at one point in time. They cannot establish hiring growth or completed hires.

## Sources and coverage

| Public board | Listed postings | With pay text | Department groups |
| --- | ---: | ---: | ---: |
| [Figma · Greenhouse](https://job-boards.greenhouse.io/figma) | 152 | 95 | 13 |
| [Linear · Ashby](https://jobs.ashbyhq.com/linear) | 33 | 9 | 3 |
| [Palantir · Lever](https://jobs.lever.co/palantir) | 315 | 0 | 21 |
| [Ramp · Ashby](https://jobs.ashbyhq.com/ramp) | 180 | 173 | 14 |
| **Total** | **680** | **277** | **51** |

## How to read the CSV

We used the [JobDelta](https://apify.com/pppdk/jobdelta-ats-jobs-scraper) parser directly against each public ATS feed with no filters. All four reads succeeded. The timestamp records the start of each check in UTC. Each distinct `board` and `jobId` pair counts once, even when the posting lists several locations. Different IDs may describe similar roles.

Every posting had a `department` label. We kept each label intact, including team names where Ashby or Lever used them in place of departments. Employers define their own groups. For example, Palantir lists Dev and Engineering separately.

`postings_with_salary_text` counts nonempty `salary` values. JobDelta looks for labeled currency ranges in Greenhouse descriptions and reads designated compensation fields on Ashby and Lever. Palantir returned 315 postings with no pay text in those fields. Pay information may still appear elsewhere in a listing. This measures extraction coverage. It cannot establish how transparent employers are about pay.

## Repeat the analysis

1. [Preview the four-company snapshot on Apify](https://apify.com/pppdk/jobdelta-ats-jobs-scraper/examples/export-hiring-signals-by-department?utm_source=github&utm_medium=method). Opening the example is free. Each successful board costs $0.012, or $0.048 for all four. Review the boards and budget before running.
2. Check the run’s `SUMMARY` for failed or skipped boards, zero matches and the expected number of rows. Export the entire raw dataset as a JSON array with original field names. Save it as `snapshot.json`.
3. Download [departments.py](departments.py) and run the following with Python 3.9 or newer. It uses the standard library and never makes a network request.

```sh
python3 departments.py snapshot.json > departments.csv
```

The result uses the six columns in the sample. JobDelta stamps one time per run, while the original sample used the time each feed was checked separately. Company labels may use the source slug. An exact number of listings can change within minutes. The script rejects monitor events, conflicting duplicates and mixed timestamps.

For a spreadsheet, group a single snapshot by `board` and `department` in a pivot table and count distinct `jobId` values within each board. Import employer text as plain text.
