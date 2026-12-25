"""Analyse the Hillstrom randomised email test, retaining only aggregate results."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent
ARMS = ("No E-Mail", "Mens E-Mail", "Womens E-Mail")
CHANNELS = ("Web", "Phone", "Multichannel")
Z = 1.95996398454


def aggregate(source):
    groups = defaultdict(lambda: dict(n=0, visit=0, conversion=0, spend=0, squares=0))
    with source.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            arm, channel = row["segment"], row["channel"]
            visit, sale, spend = int(row["visit"]), int(row["conversion"]), float(row["spend"])
            if (arm not in ARMS or channel not in CHANNELS or not 0 <= sale <= visit <= 1
                    or spend < 0 or not math.isfinite(spend) or (spend > 0) != bool(sale)):
                raise ValueError("Check assignment, channel or outcome fields")
            cents = round(spend * 100)
            for audience in ("All", channel):
                g = groups[audience, arm]
                g["n"] += 1
                g["visit"] += visit
                g["conversion"] += sale
                g["spend"] += cents
                g["squares"] += cents ** 2
    if [groups["All", a]["n"] for a in ARMS] != [21306, 21307, 21387]:
        raise ValueError("Expected the original 64,000 assignments")
    return groups


def moments(group, metric):
    """Mean and estimated variance of that mean, including zero spend."""
    n = group["n"]
    total = group[metric]
    squares = group["squares"] if metric == "spend" else total
    unit = 100 if metric == "spend" else 1
    return total / n / unit, (squares - total**2 / n) / (n * (n - 1)) / unit**2


def compare(group, baseline, metric):
    mean, variance = moments(group, metric)
    base, other_variance = moments(baseline, metric)
    diff = mean - base
    radius = Z * math.sqrt(variance + other_variance)
    return dict(value=mean, delta=diff, low=diff-radius, high=diff+radius)


def report(groups):
    output = {}
    for audience in ("All", *CHANNELS):
        cells = []
        for arm in ARMS:
            g = groups[audience, arm]
            cell = dict(arm=arm, n=g["n"], visits=g["visit"], orders=g["conversion"],
                        dollars=g["spend"]/100)
            for metric in ("visit", "conversion", "spend"):
                if arm == ARMS[0]:
                    cell[metric] = {"value": moments(g, metric)[0]}
                else:
                    cell[metric] = compare(g, groups[audience, ARMS[0]], metric)
            cells.append(cell)
        output[audience] = cells
    return output


def write(data):
    fields = ["audience", "arm", "assigned", "visitors", "buyers", "spend_usd",
              "metric", "per_person", "change_vs_holdout", "lower_95", "upper_95"]
    with (ROOT / "effects.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(fields)
        for audience, cells in data.items():
            for c in cells:
                for metric in ("visit", "conversion", "spend"):
                    m = c[metric]
                    writer.writerow([audience, c["arm"], c["n"], c["visits"], c["orders"],
                                     c["dollars"], metric, *[round(m[k], 8) if k in m else ""
                                     for k in ("value", "delta", "low", "high")]])
    html = ROOT / "Email-Lift.html"
    before, tag, rest = html.read_text(encoding="utf-8").partition("const results = ")
    _, end, after = rest.partition("; // end results")
    if not tag or not end:
        raise ValueError("Missing dashboard data markers")
    html.write_text(before + tag + json.dumps(data, separators=(",", ":")) + end + after,
                    encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    write(report(aggregate(args.csv)))
