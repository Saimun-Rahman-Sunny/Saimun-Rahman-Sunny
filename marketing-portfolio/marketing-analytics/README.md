[← Portfolio](../)

# Marketing performance dashboard

**Does a cheaper click mean a cheaper customer?** Across 15 campaigns in this sample, Google Ads cost ₹2.50 per click and Facebook Ads cost ₹1.79. The order reversed when comparing cost per customer. Google’s CPA was **24.3% lower**.

[View the five-slide case study](Marketing-Case-Study.pdf) · [Browser dashboard](Marketing-Analytics.html) · [Power BI report](Marketing-Analytics.pbix) · [Channel data](channel-summary.csv) · [Campaign data](campaign-summary.csv)

![Dashboard overview with monthly revenue and spend, conversion funnel and channel scorecard](Preview.png)

## The comparison

| Metric | Google Ads | Facebook Ads |
| --- | ---: | ---: |
| Cost per click | ₹2.50 | ₹1.79 |
| Leads becoming customers | 2.81% | 1.83% |
| Cost per customer | ₹742.31 | ₹980.33 |
| Return on ad spend | 5.89× | 4.48× |

Google’s stronger lead conversion makes it worth testing a small increase in high-intent search spend. Keep a control group and track qualified leads and cost per customer. Differences in audiences and campaign objectives limit what this comparison alone can tell us.

Email recorded the highest ROAS at 12.10×. Some recipients may already know the brand, so a useful follow-up would be to test an email sequence among comparable groups of warm leads.

## Explore the dashboard

- **Browser** — Open [Marketing-Analytics.html](Marketing-Analytics.html) on GitHub, choose the download button, then open the saved file locally. Filter the data by year, quarter, channel, campaign, device or city. The dashboard has an embedded snapshot and works offline. The recommendations describe the entire period.
- **Power BI** — Download [Marketing-Analytics.pbix](Marketing-Analytics.pbix) and open it in Power BI Desktop. It includes an overview and two comparison pages. Before refreshing, point the three Excel sources to the matching filenames in [Data](Data/). The model and report structure were inspected programmatically. Desktop rendering and refresh remain unverified.
- **Excel** — Compare the [original workbooks](Original-Excel/) with the [cleaned workbooks](Data/). In this source, Campaign.xlsx holds channel information and Channel.xlsx holds campaign information.

## Reproduce the results

From this folder, run the following commands with Python 3 installed. They regenerate the two summary CSV files from the original workbooks.

```sh
python -m pip install pandas openpyxl
python analyse.py
```

The [analysis script](analyse.py) removes 150 exact duplicates from 14,730 rows and checks for conflicting IDs and unmatched lookup keys. Of 14,580 unique events, 10,927 fall within the source report’s six channels. Direct, organic search, referral and affiliate are excluded to preserve that scope. Affiliate also has recorded spend.

The report spans January 2023 through December 2024. All monetary amounts are in INR. The six selected channels recorded 34,700 customer acquisitions, ₹20.32 million in spend and ₹109.43 million in attributed revenue. ROAS of 5.39× measures attributed revenue per rupee spent. Profitability depends on costs and margins outside this dataset.

| Metric | Calculation | Overall |
| --- | --- | ---: |
| CTR | Clicks ÷ impressions | 2.97% |
| CPC | Spend ÷ clicks | ₹1.78 |
| CPA | Spend ÷ customers | ₹585.58 |
| ROAS | Attributed revenue ÷ spend | 5.39× |
| Lead conversion | Customers ÷ leads | 2.68% |

The [DAX measures](DAX-Measures.txt) count each event ID once in the original embedded data. All ratios use totals for the current selection. Zero denominators return a blank.

## Credit

Adapted from [Yaman Kumar’s Marketing Funnel Analysis](https://github.com/Yamankumar445/Marketing-Funnel-Analysis/tree/1437ccc3348de6bc447de2f51cab9e364af238c3) under the [MIT licence](LICENSE). The source project supplied the original report and workbooks. This AI-assisted practice adaptation adds duplicate handling, a revised report design, campaign comparisons, a standalone browser dashboard and proposed experiments. No campaigns were run for this study.
