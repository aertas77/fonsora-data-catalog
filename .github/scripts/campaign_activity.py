"""Record public Fonsora activity totals and compare counters from the same period."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://fonsora.net/data/activity.json"
METRICS = {
    "datasets_crawled": "Distinct editions reached by a recognized crawler",
    "crawler_requests": "Recognized crawler requests",
    "page_views": "Dataset page views",
    "csv_downloads": "Full CSV responses",
    "parquet_downloads": "Full Parquet responses",
}


def snapshot():
    headers = {"Accept": "application/json", "User-Agent": "FonsoraReleaseVerifier/1.0"}
    with urlopen(Request(URL, headers=headers), timeout=30) as response:
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("The activity endpoint did not return a successful JSON response")
        data = json.load(response)
    if any(type(data.get(key)) is not int or data[key] < 0 for key in METRICS):
        raise ValueError("Activity counters are unavailable")
    return {
        "observed_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "since": data["since"],
        **{key: data[key] for key in METRICS},
    }


def report(current, initial=None):
    lines = [
        "# Fonsora campaign activity", "",
        f"Public site totals at {current['observed_utc']}.",
        "Page and file totals include all visitors. The crawler counters use recognized user agents.", "",
    ]
    if initial is not None:
        different_period = initial["since"] != current["since"] and any(initial[k] for k in METRICS)
        if different_period or any(current[k] < initial[k] for k in METRICS):
            lines.append("The counter history changed. A difference from the first observation is unavailable.")
            initial = None
    lines += ["", "| Metric | Total | Change since first observation |", "|---|---:|---:|"]
    for key, label in METRICS.items():
        change = f"{current[key] - initial[key]:+,}" if initial is not None else "—"
        lines.append(f"| {label} | {current[key]:,} | {change} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    counts = snapshot()
    first = json.loads(args.baseline.read_text()) if args.baseline and args.baseline.exists() else None
    args.output.write_text(json.dumps(counts, indent=2) + "\n")
    summary = report(counts, first)
    print(summary)
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as handle:
            handle.write(summary)
