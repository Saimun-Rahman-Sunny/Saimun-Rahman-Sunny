"""Run offline checks across the portfolio with Python 3.10+."""
import csv
import json
import math
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def embedded(file, marker):
    code = (ROOT / file).read_text(encoding="utf-8").split(marker, 1)[1]
    return json.JSONDecoder().raw_decode(code)[0]


def rows(file):
    with (ROOT / file).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def email():
    data = embedded("email-lift/Email-Lift.html", "const results = ")
    overall = data["All"]
    assert [d["n"] for d in overall] == [21306, 21307, 21387]
    for i, arm in enumerate(overall):
        for key in ("n", "visits", "orders", "dollars"):
            assert math.isclose(arm[key], sum(cells[i][key] for k, cells in data.items() if k != "All"))
    effects = rows("email-lift/effects.csv")
    assert len(effects) == 36
    for e in effects:
        cells = data[e["audience"]]
        cell = next(c for c in cells if c["arm"] == e["arm"])
        metric = e["metric"]
        value = {"visit":"visits","conversion":"orders","spend":"dollars"}[metric]
        m = cell[metric]
        assert math.isclose(cell[value]/cell["n"], float(e["per_person"]), abs_tol=1e-8)
        if "delta" in m:
            assert m["low"] <= m["delta"] <= m["high"]
            assert math.isclose(m["delta"], m["value"] - cells[0][metric]["value"], abs_tol=1e-8)
            for k, field in [("delta","change_vs_holdout"),("low","lower_95"),("high","upper_95")]:
                assert math.isclose(m[k], float(e[field]), abs_tol=1e-8)
    print("Email · 64,000 assignments, 36 effect rows")


def ads():
    data = embedded("marketing-analytics/Marketing-Analytics.html", "const data=")
    assert sum(r[13] for r in data) == 34700
    for level, index, expected in [("channel",2,6),("campaign",3,15)]:
        report = rows("marketing-analytics/" + level + "-summary.csv")
        assert len(report) == expected == len({r[index] for r in data})
        for row in report:
            group = [r for r in data if r[index] == row[level.title()+"_Name"]]
            fields = "Impressions Clicks Leads MQLs SQLs Customers Ad_Spend_INR Revenue_INR".split()
            totals = [sum(r[i] for r in group) for i in range(8,16)]
            for value, col in zip(totals,fields):
                assert math.isclose(value, float(row[col]), abs_tol=0.001)
            im, cl, le, _, _, cu, sp, revenue = totals
            rates = dict(CTR=100*cl/im, CPC=sp/cl, CPA=sp/cu, ROAS=revenue/sp, CVR=100*cu/le)
            for k, v in rates.items():
                assert math.isclose(float(row[k]), v, abs_tol=0.000051)
    with ZipFile(ROOT / "marketing-analytics/Marketing-Analytics.pbix") as z:
        assert z.testzip() is None
        layout = json.loads(z.read("Report/Layout").decode("utf-16le"))
        assert [p["displayName"] for p in layout["sections"]] == ["Overview","Channels","Campaigns","Funnel"]
    print("Ads · 21 groups, 5 ratios each, 4 PBIX pages (static check)")


def visuals():
    project = ROOT / "starbucks/PowerBI"
    model = json.loads((project / "Starbucks.SemanticModel/model.bim").read_text(encoding="utf-8"))
    tables = model["model"]["tables"]
    fields = {t["name"]: {c["name"] for c in t["columns"]+t.get("measures",[])} for t in tables}
    def check(node):
        if isinstance(node,list):
            for child in node:
                check(child)
        if isinstance(node,dict):
            src = node.get("Expression",{})
            if isinstance(src,dict) and "SourceRef" in src and "Property" in node:
                entity=src["SourceRef"].get("Entity")
                if entity:
                    assert node["Property"] in fields[entity], node
            for child in node.values():
                check(child)
    files = list(project.rglob("visual.json"))
    assert len(files) == 37
    for p in files:
        v = json.loads(p.read_text(encoding="utf-8"))["visual"]
        check(v)
        if "Drinks.Mean calories" in str(v) and "Drinks.Category" in str(v):
            assert v["visualType"] == "clusteredColumnChart"
    print("Starbucks · 37 visual definitions checked against model fields")


if __name__ == "__main__":
    email()
    ads()
    visuals()
    subprocess.run([sys.executable, str(ROOT / "starbucks/Data/Sync.py")], check=True)
