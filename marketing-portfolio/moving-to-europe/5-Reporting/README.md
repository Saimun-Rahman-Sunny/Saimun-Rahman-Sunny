[← Moving to Europe?](../)

# Monthly campaign reporting

This Python script turns sample figures into a report for both countries, a list of example campaign links and a calendar of content reviews. It runs locally and does not send emails, publish posts or connect to customer accounts.

**[Read the October report](output/2026-10.md)** · [Download the files to run it yourself](../Analytics-kit.zip?raw=true)

## How to read the October example

The following numbers are simulated.

| What happened | October 2026 |
| --- | ---: |
| Visits to the country pages | 7,700 |
| Visits included in the headline test | 1,169 |
| Test visits with a checklist download | 158 |
| Enquiries that matched the proposed services | 33 |
| Consultations booked | 26 |
| Consultations attended within 30 days | 20 |

**Which number should we divide by?** To check how often the test page led to a download, divide 158 by 1,169. That gives **13.5%**. The 7,700 total includes other visits where people did not see the test page.

For consultations, 20 out of 33 suitable enquiries led to an attended meeting (**60.6%**). If the team wants to know how often people attended a meeting they booked, the answer is 20 out of 26 (**76.9%**).

## Run the example

Extract the [analytics ZIP](../Analytics-kit.zip?raw=true). Open a terminal in the extracted folder that contains `5-Reporting`. Use Python 3.9 or later. The script uses the Python standard library.

```sh
cd 5-Reporting
python -m unittest -v
python report.py --month 2026-10 --start 2027-01-11 --out example-run
```

The first command changes folders. The second runs ten tests. The last creates three files in `example-run`. October is the reporting month. The January date sets the start of the example review calendar.

| File | What it contains |
| --- | --- |
| [2026-10.md](output/2026-10.md) | Monthly totals and a separate breakdown for each country |
| [tracking.md](output/tracking.md) | Example links that identify which post a visitor came from. The sample addresses are intentionally inactive. |
| [reviews.ics](output/reviews.ics) | Tentative reminders for someone to review the content. Open as text to inspect without importing. |

## How I would measure time saved

I would time the same report with and without the script, including the time spent checking results and correcting mistakes. The example demonstrates the workflow. Actual time savings remain unmeasured.

[Sample figures](demo.json) · [Review schedule](queue.json) · [Python script](report.py) · [Tests](test_report.py) · [Workflow notes](Workflow.md)
