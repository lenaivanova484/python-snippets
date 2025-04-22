"""parse a csv into a list of dicts, with some type coercion."""
import csv
from typing import Any


def coerce(value: str) -> Any:
    if value == "":
        return None
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    return value


def parse_csv(path: str) -> list[dict]:
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({k: coerce(v) for k, v in row.items()})
    return rows


if __name__ == "__main__":
    import sys
    for row in parse_csv(sys.argv[1]):
        print(row)
