#!/usr/bin/env python3
"""Summarise a CSV with the standard library: rows, and min, max and mean per numeric column.

    python3 csv_summary.py data.csv
    python3 csv_summary.py data.csv --column price
"""

import argparse
import csv
import sys


def load(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def is_number(value):
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def summarise(rows, columns=None):
    """Per column: how many values parsed as numbers, the min, the max and the mean."""
    if not rows:
        return {}
    columns = columns or list(rows[0].keys())
    result = {}
    for column in columns:
        values = [float(row[column]) for row in rows
                  if row.get(column) not in (None, "") and is_number(row[column])]
        if not values:
            continue
        result[column] = {
            "count": len(values),
            "min": min(values),
            "max": max(values),
            "mean": round(sum(values) / len(values), 4),
        }
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("--column", action="append", help="limit to these columns; repeatable")
    args = parser.parse_args(argv)

    header, rows = load(args.path)
    print(f"{args.path}: {len(rows)} rows, {len(header)} columns")
    summary = summarise(rows, args.column)
    if not summary:
        print("no numeric column found")
        return 0
    width = max(len(name) for name in summary)
    print(f"{'column'.ljust(width)}  {'count':>6}  {'min':>12}  {'max':>12}  {'mean':>12}")
    for name, stats in summary.items():
        print(f"{name.ljust(width)}  {stats['count']:>6}  {stats['min']:>12.4g}  "
              f"{stats['max']:>12.4g}  {stats['mean']:>12.4g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
