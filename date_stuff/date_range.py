"""iterate dates between two endpoints, inclusive."""
from datetime import date, timedelta
from typing import Iterator


def daterange(start: date, end: date, step_days: int = 1) -> Iterator[date]:
    if step_days <= 0:
        raise ValueError("step_days must be positive")
    current = start
    while current <= end:
        yield current
        current += timedelta(days=step_days)


def month_starts(start: date, end: date) -> list[date]:
    out = []
    y, m = start.year, start.month
    while date(y, m, 1) <= end:
        out.append(date(y, m, 1))
        m += 1
        if m > 12:
            m = 1
            y += 1
    return out


if __name__ == "__main__":
    for d in daterange(date(2025, 1, 1), date(2025, 1, 7)):
        print(d)
    print(month_starts(date(2025, 1, 1), date(2025, 6, 1)))
