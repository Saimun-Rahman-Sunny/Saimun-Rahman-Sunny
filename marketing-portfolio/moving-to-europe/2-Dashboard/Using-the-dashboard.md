# How to show the numbers

Every value in this folder is fictional. The PDF and Power BI project use the same six months of examples for Portugal and Germany. The PDF has linked views. It is an independently rendered companion, not a screen capture. Open it in a PDF reader that supports internal links.

## Open in Power BI

1. Extract the complete kit into a short local path on Windows. Keep the folder names together.
2. Use a current Microsoft Power BI Desktop with Power BI Projects and the enhanced PBIR format supported. Enable those options under Preview features if your installation requires them. Restart after changing settings.
3. Open PowerBI/Move.pbip or PowerBI/Move.Report/definition.pbir. The relative path should load Move.SemanticModel. Refresh to read the embedded M table. No credentials or external data are needed.
4. Use the country and month selectors separately on each page. Clear them to return to full totals. A table may scroll horizontally on smaller displays. For a demonstration on a phone, open Campaign-dashboard.pdf.
5. To modify the demo, make a backup and edit the synthetic aggregate file in 5-Reporting. Close Desktop and run python build.py from 2-Dashboard. This overwrites the authored PBIP definitions. Reopen and refresh. The PDF is a fixed sample and will not refresh. Do not use this to process personal data.

Microsoft references • [Projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview), [report format](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report) and [model folder](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset).

## Acceptance checks

With filters cleared there should be 40,400 site sessions, 18,242 organic sessions, 809 checklist download sessions, 270 tax guide downloads, 172 qualified leads and 89 attended consultations. Germany alone should show 17,286 sessions and 38 attended. October across both should show 20 held meetings. Check totals after a refresh.

The project has three report tabs, 30 native visuals and 31 DAX measures. JSON, file paths, outer schemas, visual positions, aggregate values and field references were checked locally. Power BI Desktop rendering, engine execution and platform-specific requirements remain unverified. The source is a PBIP project, with no compiled PBIX file.

## Measurement agreement to propose

Use one row per month and destination. Destination refers to content viewed, not a person's address or citizenship. For sessions touching multiple markets, assign the first eligible destination only. Use a single agreed reporting time zone and exclude internal and automated traffic. Assign mixed-country content to a separate bucket in production. Do not double count. Keep unmatched source data visible in production and leave unavailable counts missing. This example accepts only complete, nonnegative aggregate rows.

| Field | Proposed owner and counting rule |
| --- | --- |
| Sessions, Organic | Web analytics. Country-page sessions and the subset from organic search. |
| SearchViews, SearchClicks | Search Console. Impressions and clicks for fixed canonical country URL sets. Clicks divided by impressions gives search CTR. [Definitions](https://support.google.com/webmasters/answer/7042828?hl=en) |
| LinkedViews, LinkedClicks | LinkedIn owner. Organic impressions and outbound link clicks on destination-labelled posts in the reporting month. Use consistent exports. If only total interactions are available, mark link CTR unavailable. |
| LandA, LandB | Site owner. Eligible sessions exposed to the question or descriptive headline. One variant per session. Confirm the unit of randomisation and exclusions separately before testing. |
| FileA, FileB | Site owner. Count eligible sessions with at least one verified successful checklist delivery in the same session. Deduplicate repeat requests. A button click, email send or form completion alone does not count. |
| TaxRequests, TaxDownloads | Approved campaign system. Unique requesters of the separate GPI tax guide by request month, then unique requesters with a confirmed delivery of the file on download within 30 days. This is a second resource, counted separately. |
| Enquiries | CRM. First valid enquiry per person by month and first destination. Exclude spam, test records and duplicates in the company system. |
| Qualified | An adviser or authorised owner confirms the enquiry is within the agreed market and service remit. A checklist download never qualifies a lead on its own. |
| Booked, Held | Within 30 days of the original enquiry, count each qualified person once at each achieved stage. Held requires a completed meeting. Exclude cancellations and no-shows. Keep unmatured cohorts out of comparisons. |

Ratios are calculated from sums. A zero denominator leaves a blank in DAX. The script prints n/a. Held per qualified is the principal business conversion measure. Attendance rate uses booked as denominator. This model has no user-level join between downloads and leads. It cannot show that a headline caused an enquiry.

## Reading the test

Question A records 413/2,977 and plain label B records 396/3,195. The apparent lift is about 1.5 percentage points. Before estimating a winner, ask why the session counts differ under a proposed equal split. The illustrative diagnostic uses |A − B| / √(A + B) and flags values at or above 2.576. For the pooled example that is 2.77. Repeat sessions, filtering or unequal assignment can invalidate any simple interpretation. Investigate on the actual randomisation unit with an analyst. The check is neither a test of lift nor sufficient clearance to launch.
