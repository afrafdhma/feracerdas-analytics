"""Ringkasan jumlah pesanan per status."""
from collections import Counter


def status_counts(orders):
    return dict(Counter(order["status"] for order in orders))
