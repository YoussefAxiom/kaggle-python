"""Titanic passenger report, written with the standard library only.

Built while working through the Kaggle Learn "Python" course. Every feature the
course teaches shows up here: variables and arithmetic, functions, booleans and
conditionals, lists, loops and list comprehensions, strings, dictionaries, and
reading a data file.

Run it with:  python3 analysis.py
"""

import csv
from collections import Counter

DATA = "data/titanic.csv"


def load_rows(path=DATA):
    """Read the CSV into a list of dictionaries, one per passenger."""
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def to_number(value):
    """CSV gives us strings; empty cells become None instead of crashing."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def survival_rate(rows):
    if not rows:
        return 0.0
    survivors = [row for row in rows if row["Survived"] == "1"]
    return len(survivors) / len(rows) * 100


def rate_by(rows, column):
    """Survival rate for every value of one column, sorted by that value."""
    groups = {}
    for row in rows:
        groups.setdefault(row[column], []).append(row)
    return {value: round(survival_rate(members), 1) for value, members in sorted(groups.items())}


def age_band(age):
    if age is None:
        return "unknown"
    if age < 18:
        return "under 18"
    if age < 30:
        return "18-29"
    if age < 50:
        return "30-49"
    return "50+"


def main():
    rows = load_rows()
    ages = [to_number(row["Age"]) for row in rows]
    fares = [to_number(row["Fare"]) for row in rows]
    known_ages = [age for age in ages if age is not None]

    print(f"passengers: {len(rows)}")
    print(f"survived: {sum(1 for row in rows if row['Survived'] == '1')} "
          f"({survival_rate(rows):.1f}%)")

    print("\nsurvival by sex")
    for sex, rate in rate_by(rows, "Sex").items():
        print(f"  {sex:<8} {rate:>5}%")

    print("\nsurvival by passenger class")
    for klass, rate in rate_by(rows, "Pclass").items():
        print(f"  class {klass}  {rate:>5}%")

    print("\nsurvival by age band")
    bands = {}
    for row in rows:
        bands.setdefault(age_band(to_number(row["Age"])), []).append(row)
    for band in ["under 18", "18-29", "30-49", "50+", "unknown"]:
        if band in bands:
            print(f"  {band:<9} {survival_rate(bands[band]):>5.1f}%  ({len(bands[band])} people)")

    print("\nembarkation ports")
    ports = Counter(row["Embarked"] or "unknown" for row in rows)
    for port, count in ports.most_common():
        print(f"  {port}: {count}")

    print("\nage")
    print(f"  known: {len(known_ages)} of {len(rows)}")
    print(f"  mean: {sum(known_ages) / len(known_ages):.1f}  "
          f"min: {min(known_ages):.0f}  max: {max(known_ages):.0f}")

    known_fares = [fare for fare in fares if fare is not None]
    print(f"\nfare\n  mean: {sum(known_fares) / len(known_fares):.2f}  "
          f"max: {max(known_fares):.2f}")

    paid_most = max(rows, key=lambda row: to_number(row["Fare"]) or 0)
    print(f"  highest fare: {paid_most['Name']} ({to_number(paid_most['Fare']):.2f})")

    families = [row for row in rows if int(row["SibSp"]) + int(row["Parch"]) >= 3]
    print(f"\ntravelling with three or more relatives: {len(families)} "
          f"(survival {survival_rate(families):.1f}%)")


if __name__ == "__main__":
    main()
