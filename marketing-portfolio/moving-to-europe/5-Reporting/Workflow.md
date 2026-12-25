# Monthly reporting and content review

This demonstration runs locally with Python 3.9 or newer and its standard library. It requires no API key or online account. Use fictional aggregates only in this copy. It cannot email, publish, call a CRM, install a schedule or create a calendar appointment by itself.

Run from 5-Reporting after extracting the bundle.

~~~text
python -m unittest -v
python report.py --month 2026-10 --start 2027-01-11 --out example-run
~~~

Ten tests cover totals, month selection, missing coverage, zero denominators, invalid counts, duplicate rows, extra fields, calendar output, held items and content identifiers. The output folder already contains an example. Change the output directory to preserve previous reports.

## Inputs and outputs

- demo.json is a six-month simulation. The dashboard notes define all fields and proposed owners.
- queue.json contains relative days for sample review slots. The January date is illustrative and does not assume the team's schedule. Use draft, in-review, hold or approved. Hold excludes an item. All other statuses create only tentative review reminders.
- The monthly Markdown file contains totals, a country split, allocation checks and space for a decision.
- tracking.md contains example campaign tags on the reserved example.invalid domain. Link tags identify content, never readers. Replace destinations only in a company-approved version. The generated list is for LinkedIn placements.
- reviews.ics is an offline calendar file. Inspect in a text editor. Import only after checking approval, dates, time zone, existing entries and the target calendar. Draft reminders are never a publication queue.

## Proposed production process

1. Obtain written scope, field definitions and owner approval. Agree how to handle consent, duplicate entries, missing events and deletion. Use company controls and least-privilege access.
2. An authorised analyst produces signed-off aggregate counts in an approved location. Reconcile each platform to the same period. Keep source-level identifiers inside the company.
3. Check support for incomplete data and for the agreed campaign markets before adapting the demo. Run tests, compare results with the manual report and investigate discrepancies.
4. The marketing lead checks the decision line. An authorised reviewer signs off all copy, links, versions and audience settings before publication. Route a change back for review. Disable any future automation on mismatches or revoked permissions.
5. Archive the approved version and run log under the company's retention rules. Keep a manual fallback. The example does not enable live data connections.

## Measure the time honestly

Use three comparable run pairs. Record hands-on collection, cleaning, preparation, checks, exception handling and rework for the same deliverable. Separate initial setup from recurring effort. Compare like-for-like outputs including missing-data handling. Record the median of the paired differences. Multiply by the real number of runs per month and divide by 60 to report estimated monthly hours. Keep negative differences. No saving has been demonstrated yet.

| Run | Manual minutes | Assisted minutes including QA | Errors and rework | Difference | Reviewer |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
