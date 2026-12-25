"""Generate a reproducible East Java demand fixture as CSV."""
import argparse
import calendar
import csv
import random
import sys
from datetime import date

CITIES = {
    "Surabaya": (-7.2575, 112.7521),
    "Malang": (-7.9666, 112.6326),
    "Kediri": (-7.8480, 112.0178),
    "Madiun": (-7.6298, 111.5239),
}
MONTHLY_BASE = (18, 20, 25, 30, 24, 21, 18, 22, 20, 25, 28, 36)


def generate(seed, year=2025):
    rng = random.Random(seed)
    order_id = 0
    for month, base in enumerate(MONTHLY_BASE, 1):
        for day in range(1, calendar.monthrange(year, month)[1] + 1):
            for _ in range(base + rng.randint(-5, 5)):
                order_id += 1
                city = rng.choice(tuple(CITIES))
                lat, lon = CITIES[city]
                yield dict(order_id=order_id, date=date(year, month, day).isoformat(),
                           city=city, latitude=round(lat + rng.uniform(-.015, .015), 6),
                           longitude=round(lon + rng.uniform(-.015, .015), 6),
                           sku=rng.choice(("KOPI", "GULA", "TEH")), units=rng.randint(1, 12))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--year", type=int, default=2025)
    args = parser.parse_args()
    rows = generate(args.seed, args.year)
    first = next(rows)
    writer = csv.DictWriter(sys.stdout, fieldnames=first.keys())
    writer.writeheader()
    writer.writerow(first)
    writer.writerows(rows)


if __name__ == "__main__":
    main()
