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

`postings_with_salary_text` counts nonempty `salary` values. JobDelta looks for labeled currency ranges in Greenhouse descriptions and reads designated compensation fields on Ashby and Lever. Palantir returned 315 postings with no pay text in those fields. Pay information may still appear elsewhere in a listing. Use this column to measure extraction coverage, not to rank employers on pay transparency.
