from datetime import date, datetime
from unittest import TestCase
from kpi import daily_kpis


class KpiTests(TestCase):
    def test_delivered_trip(self):
        now = datetime(2025, 1, 1)
        row = dict(delivered_at=now, due_at=now, distance_km=5, cost_idr=10000, capacity_kg=10, kg=8)
        self.assertEqual(daily_kpis(date(2025, 1, 1), [row], [5, 5]),
                         dict(date="2025-01-01", delivered=1, on_time=100, utilization=80, cost_per_km=2000, forecast=5))
