"""Validate the supplied data against the two embedded reports. Use --write to refresh."""
import argparse
import csv
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DASHBOARD = ROOT / "Dashboard.html"
MODEL = ROOT / "PowerBI/Starbucks.SemanticModel/model.bim"
TABLES = {
    "Drinks": ("menu", "Menu-US"),
    "Footprint": ("stores", "Stores-FY26"),
    "Annual": ("years", "Annual-USDm"),
    "Quarterly": ("q", "Quarterly-FY26"),
    "Loyalty": ("rewards", "Rewards-US"),
}
MENU = dict(ID="id", Drink="name", Category="cat", Preparation="prep", Protein_g="protein",
            Caffeine_mg="caff", Sugar_g="sugar", Calories="kcal", Source="source")


def cast(value):
    if value is None or value == "" or any(c in value for c in '<>\r\n'):
        raise ValueError("Check the CSV labels")
    try:
        n = float(value)
    except ValueError:
        return value
    if not math.isfinite(n):
        raise ValueError("Non-finite number")
    return int(n) if n.is_integer() else n


def read(name):
    with (ROOT / "Data" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return [{key: cast(v) for key, v in row.items()} for row in csv.DictReader(f)]


def power_query(v):
    if isinstance(v, str):
        # M escapes double quotes by doubling them.
        return '"' + v.replace('#(', '#(#)(').replace('"','""') + '"'
    return str(v)


def update_model(table, rows):
    columns = [c["sourceColumn"] for c in table["columns"]]
    if table["name"] == "Drinks":
        columns = [MENU[c] for c in columns]
    expression = table["partitions"][0]["source"]["expression"]
    indices = [i for i, line in enumerate(expression) if line.strip().startswith("{")]
    if len(indices) != len(rows):
        raise ValueError("Review report layout and row count for " + table["name"])
    diff = False
    for i, record in zip(indices, rows):
        values = [record[col] for col in columns]
        row = expression[i].strip().rstrip(",")[1:-1]
        # Current snapshots contain simple numbers and quoted text only.
        parsed = next(csv.reader([row], skipinitialspace=True))
        if [cast(x) for x in parsed] != values:
            diff = True
            expression[i] = "        {" + ", ".join(map(power_query, values)) + "}" + (
                "," if i != indices[-1] else "")
    return diff


def sync(write=False):
    subprocess.run([sys.executable, str(ROOT / "Data/Check-Data.py")], check=True)
    html = DASHBOARD.read_text(encoding="utf-8")
    prefix, marker, rest = html.partition("const DB=")
    embedded, end = json.JSONDecoder().raw_decode(rest)
    source = {key: read(name) for key, name in TABLES.values()}
    source["sources"] = read("References")
    if not all(r["source"].startswith("https://www.starbucks.com/menu/") and r["oz"] == 16
               for r in source["menu"]):
        raise ValueError("Check nutrition links and serving sizes")
    if not all(r["URL"].startswith("https://") for r in source["sources"]):
        raise ValueError("Check the source register")
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    tables = model["model"]["tables"]
    if {t["name"] for t in tables} != set(TABLES):
        raise ValueError("Review the model tables")
    changed = [t["name"] for t in tables if update_model(t, source[TABLES[t["name"]][0]])]
    mismatch = [k for k in source if embedded.get(k) != source[k]]
    if not write and (changed or mismatch):
        raise ValueError(f"Snapshot mismatch. Power BI {changed}, HTML {mismatch}")
    if write and changed:
        MODEL.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if write and mismatch:
        js = json.dumps(source, ensure_ascii=False, separators=(",", ":"))
        DASHBOARD.write_text(prefix + marker + js + rest[end:], encoding="utf-8")
    print("Checked six browser datasets and five Power Query snapshots.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update validated, same-shape snapshots")
    sync(parser.parse_args().write)
