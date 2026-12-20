"""Rebuild the campaign and channel summaries from the original Excel files."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Original-Excel"
CHANNELS = ["Google Ads", "Facebook Ads", "Instagram Ads",
            "Email Marketing", "LinkedIn Ads", "YouTube Ads"]
TOTALS = ["Impressions", "Clicks", "Leads", "MQLs", "SQLs", "Customers",
          "Ad_Spend_INR", "Revenue_INR"]


def summarise(events, keys):
    report = events.groupby(keys)[TOTALS].sum()
    # Empty denominators stay blank. Rates use totals within each group.
    def ratio(numerator, denominator):
        return report[numerator].div(report[denominator].replace(0, float("nan")))

    report["CTR"] = 100 * ratio("Clicks", "Impressions")
    report["CPC"] = ratio("Ad_Spend_INR", "Clicks")
    report["CPA"] = ratio("Ad_Spend_INR", "Customers")
    report["ROAS"] = ratio("Revenue_INR", "Ad_Spend_INR")
    report["CVR"] = 100 * ratio("Customers", "Leads")
    return report


def main():
    raw = pd.read_excel(SOURCE / "Meta Data.xlsx")
    # The source workbooks use the opposite filename for each lookup.
    channels = pd.read_excel(SOURCE / "Campaign.xlsx")
    campaigns = pd.read_excel(SOURCE / "Channel.xlsx")
    clean = raw.drop_duplicates()
    if not clean.Event_ID.is_unique or clean.Event_ID.isna().any():
        raise ValueError("Resolve missing or conflicting event IDs before aggregating.")
    if clean[TOTALS].isna().any().any():
        raise ValueError("Review missing metric values before aggregating.")
    events = clean.merge(channels[["Channel_Key", "Channel_Name"]],
                         on="Channel_Key", how="left", validate="many_to_one")
    events = events.merge(campaigns[["Campaign_Key", "Channel_Key", "Campaign_Name"]],
                          on=["Campaign_Key", "Channel_Key"], how="left", validate="many_to_one")
    if events[["Campaign_Name", "Channel_Name"]].isna().any().any():
        raise ValueError("Unmatched campaign or channel key.")
    events = events[events.Channel_Name.isin(CHANNELS)]
    print(f"{len(raw):,} rows | {len(raw) - len(clean)} duplicates | {len(events):,} in scope")
    for level, keys in [("channel", ["Channel_Name"]),
                        ("campaign", ["Channel_Name", "Campaign_Name"])]:
        report = summarise(events, keys)
        report.to_csv(ROOT / f"{level}-summary.csv", float_format="%.4f")
        print(f"{level}: {len(report)} groups, {int(report.Customers.sum()):,} customers")


if __name__ == "__main__":
    main()
