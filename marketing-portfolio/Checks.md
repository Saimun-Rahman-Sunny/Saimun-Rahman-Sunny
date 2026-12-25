# Reproducing the portfolio

Run from the marketing-portfolio folder of a full checkout. The checks read the included files locally. Use Python 3.10 or newer and Node.js 20 or newer. No database server, cloud account or API key is required.

```sh
python verify.py
node test-interactions.mjs
```

| Project | Check | Scope |
| --- | --- | --- |
| Email lift | Audience totals, original assignment sizes, differences and interval bounds | Embedded data and 36 rows in effects.csv |
| Marketing analytics | Recalculate totals and five ratios for every channel and campaign | Two CSVs, embedded rows and four-page PBIX archive structure |
| Starbucks | Match six CSVs to browser data, compare five Power Query snapshots, check report field references | [Sync script](starbucks/Data/Sync.py), [SQLite checks](starbucks/Data/Check-Data.py) and 37 native visual definitions |
| Wise | Read a quoted CSV, handle invalid position, apply a filter and generate an export | Synthetic fixtures only |
| Pension checklist | Tick, complete and reset the checklist | In-memory state |

The JavaScript tests use small stand-ins for browser elements. They check calculations, state transitions and generated export data. They do not test a browser’s visual layout, operating-system download behaviour or printer. The archive and model checks do not execute Power BI Desktop.

## Rebuild from source

- [Marketing performance](marketing-analytics/) regenerates both summaries and the offline dashboard data from the included original Excel workbooks.
- [Email lift](email-lift/) rebuilds the public experiment results from the linked source CSV. Keep the downloaded customer-level file outside this checkout.
- [Starbucks](starbucks/) includes offline snapshots. The default sync command checks without writing. Use its write mode only for reviewed data corrections.

## Manual review before presenting

1. Open the downloaded reports in the browser you will use for your interview. Check the narrow and wide layouts. Confirm the exported CSV respects the visible filters.
2. In the marketing dashboard, check the Google and Facebook comparisons, then open Budget and vary the extra cost. A zero shift should preserve total acquisitions.
3. In the Starbucks report, compare the latte and macchiato. Open the Campaign tab and confirm that clickers cannot exceed visitors.
4. Refresh the Power BI reports on Windows using the setup notes in each project. Verify the page layout, slicers and filters before presenting a live Power BI demo.
5. Check the source date and brand approval requirements before adapting any concept to a live campaign.
