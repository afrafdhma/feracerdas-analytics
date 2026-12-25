from math import ceil, sqrt, isfinite
from statistics import mean, stdev


def inventory_policy(demand, lead_days, order_cost, annual_holding_cost, z=1.645):
    if len(demand) < 2 or any(not isfinite(x) or x < 0 for x in demand):
        raise ValueError("minimal dua hari permintaan nonnegatif")
    if not all(isfinite(x) for x in (lead_days, order_cost, annual_holding_cost, z)):
        raise ValueError("parameter harus terbatas")
    if min(lead_days, order_cost, z) < 0 or annual_holding_cost <= 0:
        raise ValueError("parameter biaya atau lead time tidak valid")
    safety = z * stdev(demand) * sqrt(lead_days)
    return dict(safety_stock=ceil(safety), reorder_point=ceil(mean(demand) * lead_days + safety),
                eoq=ceil(sqrt(2 * 365 * mean(demand) * order_cost / annual_holding_cost)))


def per_product(histories, **parameters):
    return {sku: inventory_policy(daily, **parameters) for sku, daily in histories.items()}
