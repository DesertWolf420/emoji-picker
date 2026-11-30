"""Validate emoji JSON structures and report quality issues without changing data."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    with (ROOT / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def report(label, values):
    if not isinstance(values, list) or any(not isinstance(item, str) for item in values):
        raise ValueError(f"{label}: expected a list of strings")
    duplicates = sum(count - 1 for count in Counter(values).values() if count > 1)
    print(f"{label}: {len(values)} values, {sum(not x.strip() for x in values)} blank, {duplicates} repeated")
    return values


def main():
    flat = report("emojis.json", load("emojis.json"))
    categorized = load("emojis_categorized.json")
    if not isinstance(categorized, dict) or any(not isinstance(k, str) for k in categorized):
        raise ValueError("emojis_categorized.json: expected string category keys")
    combined = []
    for category, values in categorized.items():
        combined.extend(report(category, values))
    missing = set(flat) - set(combined)
    extra = set(combined) - set(flat)
    print(f"Flat values missing from categories: {len(missing)}")
    print(f"Categorized values absent from flat list: {len(extra)}")
    print("Validation completed. Reported quality issues do not automatically fail validation.")


if __name__ == "__main__":
    main()
