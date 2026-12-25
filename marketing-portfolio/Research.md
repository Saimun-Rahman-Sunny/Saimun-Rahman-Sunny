[← Portfolio](README.md)

# Research and design decisions

I used a practical test for each reference. Could an early-career marketer use it to make a decision, reproduce the numbers and explain the limits in an interview?

## Which approaches were useful?

Each dimension is scored from 0 to 2. A score of 2 means the example directly supports the portfolio use case, 1 means adaptation is needed and 0 means the relevant evidence or data is missing. These are my fit judgements for this portfolio.

| Reference | Marketing role fit | Available data | Decision value | Reproducibility | Explains clearly | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [scikit-uplift · Hillstrom email experiment](https://www.uplift-modeling.com/en/latest/tutorials/hillstrom-email-data-analysis.html) | 2 | 2 | 2 | 2 | 2 | **10/10** |
| [Google Search Central · query opportunities](https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis) | 2 | 1 | 2 | 2 | 2 | **9/10** |
| [Fivetran · cross-platform ad reporting](https://github.com/fivetran/dbt_ad_reporting/blob/main/README.md) | 2 | 2 | 2 | 2 | 1 | **9/10** |
| [Google Meridian · marketing mix modelling](https://github.com/google/meridian) | 2 | 0 | 2 | 1 | 1 | **6/10** |

### Email incrementality

The scikit-uplift tutorial compares treatment and holdout groups. I used the [original MineThatData challenge](https://blog.minethatdata.com/2008/03/) to frame a smaller commercial question. How much incremental spend would justify the cost of another send?

The new [email study](email-lift/) retains all three assignments. It checks the group sizes, reproduces the visit rates, adds purchase and spending differences with intervals, and models contribution at editable margins. The report avoids a targeting model because rare purchases and small subgroups can make a targeting rule look impressive by chance.

### Organic search

Google’s visualisation connects position and click-through rate. The [Wise project](wise-audit/) turns that reasoning into a queue of queries to inspect. It calculates CTR from totals and lets the analyst change a target explicitly. This project has no access to Wise Search Console. The included example is synthetic. Google describes [why query exports can omit traffic](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive).

### Campaign reporting

Fivetran separates performance summaries by reporting level. In the [performance dashboard](marketing-analytics/), the same validated records now supply the channel and campaign CSVs and the embedded browser data. The checks recompute metrics for each group. Comparing ratios of totals prevents a small campaign from receiving the same weight as a much larger one.

The source is aggregated by event, without user identifiers that link funnel stages. The ratio of customers to leads is useful, but the data cannot reconstruct an individual’s path. See the distinction in [Google Analytics funnel exploration](https://support.google.com/analytics/answer/9327974).

### Why a scenario calculator is sufficient here

[Meridian’s treatment of marginal return](https://developers.google.com/meridian/docs/post-modeling/roi-mroi-response-curves) highlights the difference between historical averages and the next unit of spend. The sample does not establish causal response curves. It cannot justify a fitted, optimal budget. The planner exposes a cost assumption for extra spend and proposes a controlled test.

### Campaign evidence

The [pension checklist](pension-campaign/) follows the scope of the [official UK contact service](https://www.gov.uk/find-pension-contact-details). The [Starbucks comparison](starbucks/) uses the supplied [menu snapshot](starbucks/Data/Menu-US.csv) and keeps corporate revenue separate from drink nutrition. Neither campaign has run.

The new implementations are original portfolio work developed with AI assistance. References informed the methods. Existing project credits and dataset sources appear inside the relevant projects.
