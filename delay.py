"""Estimate delay probability using dispatch-time information only."""
from collections import defaultdict
from random import Random
from generate_orders import generate


def features(order):
    return order["city"], order["units"] >= 8


def fit(rows):
    counts = defaultdict(lambda: [0, 0])
    for row, late in rows:
        cell = counts[features(row)]
        cell[0] += int(late)
        cell[1] += 1
    return {key: (late + 1) / (n + 2) for key, (late, n) in counts.items()}


def evaluate(train, test):
    model = fit(train)
    tp = fp = fn = 0
    for row, late in test:
        predicted = model.get(features(row), 0.5) >= .5
        tp += predicted and late
        fp += predicted and not late
        fn += not predicted and late
    return tp, fp, fn


if __name__ == "__main__":
    rng = Random(123)
    train, test = [], []
    for row in generate(42):
        probability = .12 + .23 * (row["city"] == "Madiun") + .28 * (row["units"] >= 8)
        late = rng.random() < probability
        (train if row["date"] < "2025-10-01" else test).append((row, late))
    tp, fp, fn = evaluate(train, test)
    print("# Risiko keterlambatan\n")
    print("Label simulasi memakai kota, ukuran pesanan, dan noise acak. Model memakai frekuensi per kelompok dengan smoothing Laplace. Fitur hanya kota dan kuantitas yang diketahui saat pemesanan. Latih Januari–September, uji Oktober–Desember 2025. Ambang tetap 0,5. Evaluasi terbatas pada data sintetis.\n")
    print(f"Latih {len(train)}, uji {len(test)}, TP {tp}, FP {fp}, FN {fn}. Precision {tp/(tp+fp):.3f}, recall {tp/(tp+fn):.3f}.")
