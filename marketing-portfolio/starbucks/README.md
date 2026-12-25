# Starbucks | The iced coffee edit

**Saimun Rahman Sunny** · Digital marketing and Power BI · December 2026

[Download the interactive dashboard](https://github.com/Saimun-Rahman-Sunny/Saimun-Rahman-Sunny/raw/refs/heads/main/marketing-portfolio/starbucks/Dashboard.html) · [Read the case study](Starbucks-Casebook.pdf) · [Watch the 18-second video](Creative/Iced-Coffee-Edit.mp4?raw=true) · [Browse the Power BI project](PowerBI/) · [Check the data](Data/Notes.md)

**Which has more caffeine, an iced latte or a caramel macchiato?** Starbucks lists about 150 mg for both standard U.S. Grande recipes. The difference is easier to spot in the sugar column. The latte has 11 g and the macchiato has 34 g.

That comparison is the starting point for a guide to choosing an iced coffee. The project combines a public-data dashboard with a two-week campaign proposal for U.S. college students aged 18+ and early-career adults.

[![Total sugar in three iced drinks](Overview.svg)](Starbucks-Casebook.pdf)

**Two-minute demo** · Open the saved HTML. Choose **Iced** and compare the latte with the macchiato. Select another pair from the filtered list to see both values and the difference. Switch the category chart from calories to sugar. The store footprint and quarterly revenue are on **Sales**. The [original concept preview](Preview.png) and casebook document the earlier layout.

The **Campaign** worksheet accepts unique visitors and unique clickers per variant. It reports the difference in percentage points and an approximate 95% interval using Wilson limits combined with the Newcombe method. Plan the sample size and end date before launch. An interval that includes zero leaves the direction uncertain.

## What the numbers show

| Finding | Marketing decision |
|---|---|
| In FY2026, net revenue rose 1.95% to $37.91 billion. Company-operated beverage revenue fell 0.56% to $22.41 billion. | Use the figures for business context. The China licensing change affects year-over-year comparisons. The filing cannot tell us which recipe sold best. |
| 22 of the 33 selected drinks are iced. This describes the sample, not customer demand. | Compare three contrasting recipes in one size so readers can make a quick choice. |
| The iced latte and iced caramel macchiato differ by 23 g of total sugar. Cold Brew lists about 205 mg caffeine and 0 g sugar. | Open with taste, then show caffeine and total sugar side by side. |

## Campaign concept

**Dark, milky or caramel?** A five-frame post invites people to compare three drinks. The email and search ad lead to the same comparison guide. Each drink links to the official Starbucks nutrition page.

<a href="Starbucks-Carousel.pdf"><img src="Creative/Instagram-1.png" width="270" alt="Dark, milky or caramel? Three iced coffee options"></a>

[Carousel](Starbucks-Carousel.pdf) · [Print leaflet](Starbucks-Leaflet.pdf) · [Email design](Email.html) · [Social and search copy](Creative/Copy.md) · [14-day calendar](Creative/Pilot-Calendar.csv)

### How the test would work

Randomly assign each eligible guide visitor to one headline and keep that assignment on repeat visits. A uses “Compare three Starbucks iced coffees.” B uses “Dark, milky or caramel?” Keep the photos, order and links identical.

The primary metric is **unique visitors who click a drink link ÷ unique guide visitors** in each group. In the proposed GA4 setup, guide_view and drink_click capture those actions. The [channel tags](Creative/Channel-Links.csv) distinguish social, email and search traffic. The print QR leads directly to the U.S. menu and sits outside the test.

The pilot has not run. The worksheet starts blank. Purchase attribution would require order data. A small sample or tracking issue would leave the test inconclusive.

## Run locally

The standalone dashboard download above is sufficient for the interactive analysis. For the full project, download the [repository ZIP](https://github.com/Saimun-Rahman-Sunny/Saimun-Rahman-Sunny/archive/refs/heads/main.zip) and extract it. Open the **marketing-portfolio/starbucks** folder. To download only this project with Git, use the following commands.

```bash
git clone --filter=blob:none --sparse https://github.com/Saimun-Rahman-Sunny/Saimun-Rahman-Sunny.git
cd Saimun-Rahman-Sunny
git sparse-checkout set marketing-portfolio/starbucks
cd marketing-portfolio/starbucks
```

1. Open **Dashboard.html** in Chrome, Edge or another modern browser. It runs locally without an account or server. The official source links need an internet connection.
2. Start at **Menu**. Select **Iced** to narrow 33 drinks to 22. Reset the filter. Under **Sales**, switch between fiscal years. **Campaign** contains a two-week plan, creative samples and a blank test calculator. **Compare** lets you preview both headlines. **Drinks** has sortable nutrition facts with a filtered CSV export. **Sources** explains the scope.
3. For a short presentation, open **Starbucks-Casebook.pdf**. Pages 2, 5 and 9 cover the dashboard, the customer question and how to test the idea.

## Edit the Power BI project

Use Power BI Desktop on Windows with support for Power BI projects and the enhanced report format. Open **PowerBI/Starbucks.pbip** in the extracted folder. Keep both sibling folders with it. Enable the project and enhanced report format options if your version lists them under Preview features. Refresh in Desktop to populate the model. You can then use Save As to create a PBIX copy.

The 4 report pages contain 37 native visuals. The five Power Query tables use typed, embedded snapshots of the data. There are 37 DAX measures. The revenue and menu tables are deliberately separate because a company-wide sales figure cannot be assigned to individual recipes. Change a snapshot in Power Query's Advanced Editor to update the model. Editing a CSV alone will not refresh either dashboard. Run the snapshot checks below before updating data. The calorie comparison uses a column chart because the categories are discrete.

Charts, cards and slicers are native Power BI objects. The branding, frames, decorative labels and campaign mock-up use page backgrounds. The featured row in Power BI stays fixed so each picture matches its measure. The web edition changes its featured selection with the filters. The web edition also has the comparison page, source directory and creative downloads. It runs separately from the Power BI project.

The report definitions passed schema and field checks. Power BI Desktop was unavailable for a live refresh or visual test. Use the web dashboard or casebook for a demo until you open the project in Desktop.

## Campaign materials

| File | Purpose |
| --- | --- |
| Starbucks-Leaflet.pdf | A4 print handout. Print at actual size. Its QR takes the reader directly to the official U.S. menu. |
| Starbucks-Carousel.pdf | Five Instagram frames, with individual 1080 × 1350 exports in Creative. |
| Creative/Iced-Coffee-Edit.mp4 | 18-second vertical video with an original instrumental loop and on-screen copy. |
| Email.html | Responsive email design for review. The main button opens the local comparison. |
| Creative/Copy.md | Captions, alt text, a short video transcript, search ad and email copy. |
| Creative/Pilot-Calendar.csv | Day-by-day launch and review plan. |
| Creative/Channel-Links.csv | Editable campaign tags for the three digital channels. |
| Data | Six CSV files with menu, finance, stores, loyalty and reference data. Includes calculation notes and reproducible checks. |
| PowerBI/Measures.txt | Human-readable DAX for reviewing each measure. |

## Reproduce the findings

Run the following from the project folder with Python 3. The script uses the standard library and an in-memory SQLite database.

```bash
python Data/Sync.py
```

The script checks all six embedded HTML datasets and the five Power Query tables against the CSVs. It calls [Check-Data.py](Data/Check-Data.py) first. For reviewed corrections with the same fields and record counts, run `python Data/Sync.py --write` then rerun the checks. Review any changed benchmark, copy, creative or historical claim separately.

The checks cover menu averages, the iced filter, the three recipe differences, FY2026 store totals, and reconciliation of revenue breakdowns. The published annual total exceeds the sum of rounded FY2026 quarters by $0.1 million.

### Primary sources

- [Starbucks FY2026 annual filing](https://www.sec.gov/Archives/edgar/data/829224/000082922426000162/sbux-20260927.htm) and [revenue tables](https://www.sec.gov/Archives/edgar/data/829224/000082922426000162/R25.htm)
- [U.S. menu](https://www.starbucks.com/menu) and [33 individual nutrition links](Data/Menu-US.csv)
- [Quarterly releases and source register](Data/References.csv) · [Units and methodology](Data/Notes.md) · [DAX calculations](PowerBI/Measures.txt)

## What the study can establish

The U.S. menu sample uses a single standard Grande serving per recipe. Its averages describe the sample. Starbucks publishes corporate results and product groups. Those filings do not give sales for each individual drink. These figures cannot establish which featured drink sells best.

The campaign is a student proposal for U.S. adults. No ads ran, no email was sent and the dashboard collects no visitor events. The test worksheet accepts real counts if a future pilot is authorised. The QR on the leaflet has no tracking. It cannot measure scans or be counted as visits to the proposed campaign.

Independent, AI-assisted study. No commission, endorsement or access to Starbucks internal systems. The product illustrations were generated for this concept. Starbucks owns its trademarks. The siren mark source is listed in Data/References.csv. The colour and layout direction follows a Starbucks dashboard example supplied as inspiration. The calculations and campaign use the sources documented here. Font licences are included for DM Sans and Fraunces.
