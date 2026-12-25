[← Portfolio](../)

# Marketing performance dashboard

**Which channel brought in customers at a lower cost?** Google Ads cost more per click than Facebook Ads, but its cost per customer was **24.3% lower**.

[Five-slide case study](Marketing-Case-Study.pdf) · [Power BI report](Marketing-Analytics.pbix) · [Download interactive dashboard](https://github.com/Saimun-Rahman-Sunny/Saimun-Rahman-Sunny/raw/refs/heads/main/marketing-portfolio/marketing-analytics/Marketing-Analytics.html)

Start with **Overview** for revenue, ad spend, customers and return on ad spend. Open **Channels** to compare costs, **Campaigns** to explore individual campaigns or **Funnel** to see how leads became customers.

Open the saved HTML file in a browser. It works offline. Choose a year or channel, or tap **Filters** for more options. Tap **Month** to see trends over time.

![Browser overview showing revenue and spending by channel, return on ad spend, click-through rate and acquisition costs](Preview.png)

## Try a ₹1 lakh budget

**Budget** starts with historical spend shares. The default example moves 15% of the Facebook allocation to Google and assumes a 10% increase in CPA on that new Google spend. It produces an estimated **0.81 additional acquisitions** against a baseline of 170.77. That difference is too small to justify a confident switch on its own.

Increase the penalty until the benefit disappears. An increase of roughly 32% in incremental Google CPA would bring it close to the historical Facebook CPA. This is a sensitivity test. It assumes constant efficiency on unchanged and removed spend. The planning tab uses all six channels, independent of report filters.

**Overview** compares the two years for the active filters. Select a quarter to compare the same quarter across years. Choose both years to see the comparison strip. Revenue is attributed revenue. The funnel divides adjacent stage totals and cannot reconstruct individual user journeys.

## The comparison

| Metric | Google Ads | Facebook Ads |
| --- | ---: | ---: |
| Cost per click | ₹2.50 | ₹1.79 |
| Leads becoming customers | 2.81% | 1.83% |
| Cost per customer | ₹742.31 | ₹980.33 |
| Return on ad spend | 5.89× | 4.48× |

Google’s stronger lead conversion makes it worth testing a small increase in high-intent search spend. Keep a control group and track qualified leads and cost per customer. Differences in audiences and campaign objectives limit what this comparison alone can tell us.

Email recorded the highest ROAS at 12.10×. Some recipients may already know the brand, so a useful follow-up would be to test an email sequence among comparable groups of warm leads.

## Project files

- **Power BI** — Open the PBIX file in Power BI Desktop. Before refreshing, point the three Excel sources to [Data](Data/). Desktop rendering and refresh have not been verified.
- **Excel** — Compare the [original](Original-Excel/) and [cleaned](Data/) workbooks. The source names are reversed. Campaign.xlsx contains channels and Channel.xlsx contains campaigns.
- **Results** — Browse the [channel summary](channel-summary.csv), [campaign summary](campaign-summary.csv), [DAX measures](DAX-Measures.txt) or [optional planning measures](Planning.dax). The optional measures are source examples to add individually in Desktop. They are separate from the original PBIX.

<details>
<summary>Data cleaning, calculations and Python instructions</summary>

From this folder, run the following commands with Python 3 installed. They regenerate the two summary CSVs and the data embedded in the HTML from the same validated workbook rows.

```sh
python -m pip install pandas openpyxl
python analyse.py
python ../verify.py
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

</details>

*Adapted from [Yaman Kumar’s Marketing Funnel Analysis](https://github.com/Yamankumar445/Marketing-Funnel-Analysis/tree/1437ccc3348de6bc447de2f51cab9e364af238c3) · [MIT licence](LICENSE). This practice project adds duplicate checks, campaign comparisons and an offline dashboard.*
