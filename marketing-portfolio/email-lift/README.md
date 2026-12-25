[← Marketing portfolio](../)

# Did the email change buying behaviour?

A 14-day retail experiment placed 64,000 existing customers into three random groups. The men’s collection email produced **about 68 additional buyers per 10,000 assignments** compared with no email. That is an estimate from the original experiment, before any assumptions about the next campaign.

[Download the interactive report](https://github.com/Saimun-Rahman-Sunny/Saimun-Rahman-Sunny/raw/refs/heads/main/marketing-portfolio/email-lift/Email-Lift.html) · [Effect estimates](effects.csv) · [Analysis code](analyse.py)

![Purchase rates for three groups in the email test](Overview.svg)

Open the saved HTML in a browser. Choose a creative, switch between purchase rate, visit rate and spend, then change the margin or sending cost. The prior purchase channel filter shows how the estimates change in smaller groups. All calculations run offline.

## The decision

**Retest the men’s collection creative with a fresh holdout.** It produced the largest observed gain in spend per assigned customer. The campaign labels refer to the merchandise shown. They tell us nothing about the recipient’s gender.

| Assigned group | Customers | Visitors | Buyers | Purchase rate | Spend per customer |
| --- | ---: | ---: | ---: | ---: | ---: |
| No email | 21,306 | 2,262 | 122 | 0.57% | $0.65 |
| Men’s collection | 21,307 | 3,894 | 267 | 1.25% | $1.42 |
| Women’s collection | 21,387 | 3,238 | 189 | 0.88% | $1.08 |

The men’s email group spent $30,311.69 in total. Attributing that entire amount to email would overstate its contribution. The holdout spent about $0.65 per person without receiving the campaign.

| Change from no email | Purchase rate, percentage points | Spend per assigned customer |
| --- | ---: | ---: |
| Men’s collection | +0.68 (95% interval +0.50 to +0.86) | +$0.77 (+$0.49 to +$1.05) |
| Women’s collection | +0.31 (95% interval +0.15 to +0.47) | +$0.42 (+$0.17 to +$0.68) |

These are separate comparisons with a common holdout. A direct head-to-head comparison would answer a different question.

## What would change the decision?

For a **hypothetical** repeat of 10,000 sends, assume a 40% gross margin and a $0.05 cost per email. The men's collection estimate gives about **$2,579** in incremental contribution before fixed costs. The break-even sending cost at this margin is about $0.31 per person. These inputs are illustrative. A 2008 experiment cannot predict how a present-day audience will respond.

For the next test, define one primary outcome in advance, randomise eligible subscribers, preserve the holdout and measure over the same 14 days. Track unsubscribes and complaints. Check that the assignment and order counts reconcile before interpreting lift.

## Method and reproducibility

- Each assignment counts once, including customers who never visited. Repeated feature combinations can represent different people. No rows were deduplicated on observed attributes.
- The estimand is the difference in mean outcomes per assigned customer. For spending, the script uses integer cents and retains the sum of squares to estimate variance.
- Approximate 95% intervals add and subtract 1.96 times the standard error of the difference. The standard error is the square root of the sum of the two group sample variances divided by their respective group sizes.
- The intervals are unadjusted for multiple comparisons. Small customer segments, rare purchases and skewed order values call for caution. Customer channel uses prior purchasing activity. Subgroup results are exploratory.
- The CSV uses proportions for visits and purchases, and US dollars for spend. Convert a rate difference to percentage points by multiplying by 100.

Download the [source CSV from the pinned public mirror](https://github.com/AdityaDabrase/ab-testing-email-marketing/raw/5866d7e8b50f46239c80d0ffa543fda501939ecc/data/raw/hillstrom.csv). Run the following from this folder with Python 3.10+.

```sh
python analyse.py /path/to/hillstrom.csv
python ../verify.py
```

The first command regenerates the effects CSV and embedded report data. Raw customer records stay outside this repository. The second checks the entire marketing portfolio offline.

**Credits** · Kevin Hillstrom, [MineThatData, March 2008 challenge](https://blog.minethatdata.com/2008/03/) · [scikit-uplift analysis of the experiment](https://www.uplift-modeling.com/en/latest/tutorials/hillstrom-email-data-analysis.html). Independent, AI-assisted reanalysis. The researcher who designed the original campaign owns the experimental work. The dashboard, calculations and repeat-send scenario were developed for this portfolio.
