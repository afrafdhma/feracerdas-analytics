from collections import Counter
from statistics import mean, median, stdev, quantiles


def describe(minutes):
    values = sorted(minutes)
    if len(values) < 2:
        raise ValueError("minimal dua pengiriman")
    q1, _, q3 = quantiles(values, method="inclusive")
    spread = q3 - q1
    inside = [v for v in values if q1 - 1.5 * spread <= v <= q3 + 1.5 * spread]
    return dict(frequency=dict(Counter(values)), mean=mean(values), median=median(values),
                stdev=stdev(values), box=[inside[0], q1, median(values), q3, inside[-1]],
                outliers=[v for v in values if v < inside[0] or v > inside[-1]])


def pareto(units_by_product):
    total = sum(units_by_product.values())
    running = 0
    rows = []
    for sku, units in sorted(units_by_product.items(), key=lambda item: (-item[1], item[0])):
        running += units
        rows.append((sku, units, running / total if total else 0))
    return rows


def boxplot(minutes):
    stats = describe(minutes)
    low, q1, middle, q3, high = stats["box"]
    start, end = min(minutes), max(minutes)
    def x(value):
        return 30 + 440 * (value - start) / max(end - start, 1)
    dots = "".join(f'<circle cx="{x(v)}" cy="40" r="3"/>' for v in stats["outliers"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 85">'
            f'<title>Waktu kirim (menit)</title><path d="M{x(low)} 40 H{x(high)}" stroke="black"/>'
            f'<rect x="{x(q1)}" y="25" width="{x(q3)-x(q1)}" height="30" fill="skyblue"/>'
            f'<path d="M{x(middle)} 25 v30 M{x(low)} 32 v16 M{x(high)} 32 v16" stroke="black"/>'
            f'{dots}<text x="30" y="78">{start} menit</text>'
            f'<text x="470" y="78" text-anchor="end">{end} menit</text></svg>')
