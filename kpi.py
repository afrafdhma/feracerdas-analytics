from datetime import timedelta
from forecast import predict


def daily_kpis(day, trips, history):
    completed = [row for row in trips if row["delivered_at"]]
    timed = [row for row in completed if row["due_at"]]
    priced = [r for r in completed if r["distance_km"] and r["cost_idr"] is not None]
    capacity = sum(r["capacity_kg"] for r in completed)
    return dict(date=day.isoformat(), delivered=len(completed),
                on_time=100 * sum(r["delivered_at"] <= r["due_at"] for r in timed) / len(timed) if timed else None,
                utilization=float(100 * sum(r["kg"] for r in completed) / capacity) if capacity else None,
                cost_per_km=float(sum(r["cost_idr"] for r in priced) / sum(r["distance_km"] for r in priced)) if priced else None,
                forecast=predict(history)["holt"] if history else None)


def report(connection):
    from psycopg.rows import dict_row
    with connection.cursor(row_factory=dict_row) as cur:
        cur.execute("SET TIME ZONE 'Asia/Jakarta'")
        cur.execute("SELECT current_date AS today")
        today = cur.fetchone()["today"]
        cur.execute("""SELECT s.id,s.delivered_at,s.due_at,s.cost_idr,s.distance_km,v.capacity_kg,
                       coalesce(sum(i.units*p.weight_kg),0) kg FROM shipment s JOIN vehicle v ON s.vehicle_id=v.id
                       LEFT JOIN orders o ON o.shipment_id=s.id LEFT JOIN order_item i ON i.order_id=o.id
                       LEFT JOIN product p ON p.id=i.product_id WHERE s.delivered_at>=current_date-6
                       GROUP BY s.id,v.id""")
        trips = cur.fetchall()
        cur.execute("""SELECT o.created_at::date AS day,sum(i.units) AS units FROM orders o
                       JOIN order_item i ON i.order_id=o.id WHERE o.created_at>=current_date-36
                       GROUP BY o.created_at::date""")
        daily = {r["day"]: int(r["units"]) for r in cur}
    results = []
    for offset in range(6, -1, -1):
        day = today - timedelta(days=offset)
        history = [daily.get(day - timedelta(days=i), 0) for i in range(30, 0, -1)]
        results.append(daily_kpis(day, [r for r in trips if r["delivered_at"].date() == day],
                                  history if daily and min(daily) < day else []))
    return results
