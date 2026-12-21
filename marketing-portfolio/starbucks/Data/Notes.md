# Data notes

The public records and menu were reviewed on 21 December 2026. Each menu row includes a Starbucks URL. The other source IDs refer to References.csv. Recipes can change after the review date.

| File | What a row means | Units and sources |
| --- | --- | --- |
| Menu-US.csv | One selected standard U.S. Grande recipe | oz is fluid ounces. kcal is calories. sugar and protein are grams. caff is approximate milligrams. cat is the study group, prep is hot, iced or blended. |
| Annual-USDm.csv | A Starbucks fiscal year | USD millions except fiscal year and Owned and Licensed counts. F1–F4. |
| Quarterly-FY26.csv | A fiscal quarter, Q1–Q4 | Revenue and Prior are FY26 and FY25 USD millions. Remaining values are signed percentage changes year over year, so 7.2 means 7.2%. Q1–Q4. |
| Stores-FY26.csv | A market or the residual group at fiscal year-end | Count of all company-operated and licensed locations. F3, Q4. |
| Rewards-US.csv | A published snapshot of U.S. active members over the prior 90 days | Millions. R1 and R3. The November figure is after FY26. |
| References.csv | A source | Stable IDs for the study, title, scope and clickable or copyable public URL. |

## How the totals work

- Revenue, operating income, advertising expense and net earnings attributable to Starbucks are distinct measures. The three product groups, the segment breakdown and the geographic breakdown each describe the same revenue. Adding across the breakdowns would count revenue multiple times.
- Beverage and Food are sales in company-operated coffeehouses. Other includes licensing and packaged goods. Owned means company-operated. ChannelDevelopment and Corporate appear separately in the segment table.
- North America is a business segment. US is a country total. China and OtherMarkets complete the geographic breakdown.
- Comparable sales, comparable transactions and ticket use eligible stores. They measure different things from the growth rate of all consolidated revenue. Avoid adding or averaging the quarterly percentages to derive full-year growth.
- The sum of displayed FY26 quarterly revenue is $37,910.5M. The published annual figure is $37,910.6M. The $0.1M rounding difference is retained.
- The market ring uses 41,607 year-end locations. Other markets is the total less the five named countries. The U.S. total includes Siren Retail.
- The financial statements contain no per-recipe units sold. The five products shown in the photo row are selected examples. The line on the menu page connects discrete category averages ordered by calories. The Sales chart represents time.
- Each selected drink counts once. For M07 vs M06 the differences are 23 g total sugar, 120 kcal and about 0 mg of caffeine. Total sugar includes naturally occurring sugar. Caffeine values are estimates.
- The sources supply no campaign clicks, purchases or ad-level revenue for this project. Company-wide advertising expense cannot be used to derive this campaign’s ROAS.

Run **python Check-Data.py** from this folder to recalculate example metrics using the Python standard library. The queries use an in-memory SQLite database and do not change the CSV files.
