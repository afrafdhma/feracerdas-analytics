from statistics import mean
from collections import Counter
from generate_orders import generate


def predict(history):
    if not history:
        raise ValueError("riwayat kosong")
    level, trend = history[0], 0
    for value in history[1:]:
        previous = level
        level = .3 * value + .7 * (level + trend)
        trend = .1 * (level - previous) + .9 * trend
    return {"naive": history[-1], "moving7": mean(history[-7:]), "holt": max(0, level + trend)}


def evaluate(values, split):
    if not 0 < split < len(values):
        raise ValueError("batas evaluasi tidak valid")
    errors = {}
    for i in range(split, len(values)):
        for name, forecast in predict(values[:i]).items():
            absolute, relative = errors.setdefault(name, ([], []))
            error = abs(forecast - values[i])
            absolute.append(error)
            if values[i]:
                relative.append(error / abs(values[i]))
    return {name: (mean(a), 100 * mean(r) if r else None) for name, (a, r) in errors.items()}


if __name__ == "__main__":
    daily = Counter()
    for row in generate(42):
        daily[row["date"]] += row["units"]
    values = list(daily.values())
    print("# Evaluasi peramalan\n\nUnit harian sintetis, seed 42, 2025. Evaluasi satu hari ke depan pada 73 hari terakhir. Model hanya melihat hari sebelumnya. MAPE mengecualikan aktual nol. Holt memakai alpha 0,3 dan beta 0,1.\n")
    print("| Model | MAE (unit) | MAPE (%) |\n| --- | ---: | ---: |")
    for name, (mae, mape) in evaluate(values, 292).items():
        print(f"| {name} | {mae:.3f} | {mape:.3f} |")
