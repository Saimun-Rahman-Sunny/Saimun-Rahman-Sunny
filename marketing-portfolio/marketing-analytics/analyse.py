"""Rebuild the campaign and channel summaries from the original Excel files."""
import json
import math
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


def load_events():
    raw = pd.read_excel(SOURCE / "Meta Data.xlsx")
    # The source workbooks use the opposite filename for each lookup.
    channels = pd.read_excel(SOURCE / "Campaign.xlsx")
    campaigns = pd.read_excel(SOURCE / "Channel.xlsx")
    clean = raw.drop_duplicates()
    if not clean.Event_ID.is_unique or clean.Event_ID.isna().any():
        raise ValueError("Resolve missing or conflicting event IDs before aggregating.")
    if clean[TOTALS].isna().any().any():
        raise ValueError("Review missing metric values before aggregating.")
    events = clean.merge(channels[["Channel_Key", "Channel_Name", "Channel_Type"]],
                         on="Channel_Key", how="left", validate="many_to_one")
    events = events.merge(campaigns[["Campaign_Key", "Channel_Key", "Campaign_Name",
                                      "Campaign_Objective", "Ad_Format"]],
                          on=["Campaign_Key", "Channel_Key"], how="left", validate="many_to_one")
    if events[["Campaign_Name", "Channel_Name"]].isna().any().any():
        raise ValueError("Unmatched campaign or channel key.")
    events = events[events.Channel_Name.isin(CHANNELS)]
    print(f"{len(raw):,} rows | {len(raw) - len(clean)} duplicates | {len(events):,} in scope")
    events = events.assign(Date=pd.to_datetime(events.Date, errors="raise"))
    validate_events(events)
    return events


def validate_events(events):
    if not all(events[k].map(math.isfinite).all() for k in TOTALS):
        raise ValueError("Missing or infinite value")
    if (events[TOTALS] < 0).any().any():
        raise ValueError("Negative metric in the event feed")
    for a, b in zip(TOTALS[:5], TOTALS[1:6]):
        if (events[a] < events[b]).any():
            raise ValueError(f"Check the funnel between {a} and {b}")
    if not events.Date.between("2023-01-01","2024-12-31").all():
        raise ValueError("Unexpected reporting period")


def refresh_dashboard(events):
    """Rebuild the offline data in the same pass as the CSV files."""
    path = ROOT / "Marketing-Analytics.html"
    fields = ["Month", "Channel_Type", "Channel_Name", "Campaign_Name", "City",
              "Device_Type", "Campaign_Objective", "Ad_Format"]
    data = events.assign(Month=events.Date.dt.strftime("%Y-%m"))
    for col in fields:
        if data[col].isna().any() or data[col].str.contains(r"[<>&\x22\x27]").any():
            raise ValueError(f"Review missing or unsupported label in {col}")
    grouped = data.groupby(fields, as_index=False)[TOTALS].sum().round(2)
    if not all(math.isclose(grouped[k].sum(), events[k].sum()) for k in TOTALS):
        raise ValueError("Dashboard totals did not reconcile")
    html = path.read_text(encoding="utf-8")
    start, mark, tail = html.partition("const data=")
    _, stop, body = tail.partition(";\n")
    if not mark or not stop:
        raise ValueError("Missing data markers")
    js = json.dumps(grouped.values.tolist(), separators=(",",":"), allow_nan=False)
    path.write_text(start + mark + js + stop + body, encoding="utf-8")


def main():
    events = load_events()
    refresh_dashboard(events)
    for level, keys in [("channel", ["Channel_Name"]),
                        ("campaign", ["Channel_Name", "Campaign_Name"])]:
        report = summarise(events, keys)
        report.to_csv(ROOT / f"{level}-summary.csv", float_format="%.4f")
        print(f"{level}: {len(report)} groups, {int(report.Customers.sum()):,} customers")


if __name__ == "__main__":
    main()
