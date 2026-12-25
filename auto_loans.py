"""Run with Python 3.9+ using python auto_loans.py. No packages required.
Simplified public demonstration. All loan records and factors are invented.
Outputs a CSV of loan estimates and an HTML chart report in the current folder.
"""
import csv
from pathlib import Path

# Count, vehicle, price CAD, balance CAD, tailpipe g CO2/km,
# electricity kWh/100 km, substitute g CO2/km when the model is missing.
GROUPS = [
    (40, "Gas car", 30000, 15000, 160, 0, None),
    (20, "Gas SUV", 40000, 30000, 250, 0, 180),
    (25, "Hybrid", 40000, 20000, 100, 0, None),
    (15, "Electric", 50000, 25000, 0, 20, None),
]
KM = 15000
GRID = 100  # illustrative grams CO2 per kWh


def estimate(price, balance, grams_km, kwh_100km, grid=GRID):
    """Return annual financed tailpipe and charging emissions in tonnes CO2."""
    if price <= 0 or min(balance, grams_km, kwh_100km, grid) < 0:
        raise ValueError("Check price, balance and emissions inputs")
    share = min(balance / price, 1)
    tailpipe = KM * grams_km
    charging = KM * kwh_100km / 100 * grid
    return tailpipe * share / 1e6, charging * share / 1e6


def portfolio():
    rows = []
    for count, name, price, balance, gas, power, proxy in GROUPS:
        # Keep a complete reference so we can measure the effect of hiding data.
        tail, charge = estimate(price, balance, gas, power)
        fallback = gas if proxy is None else proxy
        for _ in range(count):
            rows.append(dict(
                loan=len(rows) + 1, vehicle=name, price=price, balance=balance,
                missing_model=proxy is not None, tailpipe_t=tail, charging_t=charge,
                reference_t=tail + charge,
                masked_t=sum(estimate(price, balance, fallback, power))))
    return rows


def chart(title, values):
    peak = max(values.values())
    bars = []
    for label, number in values.items():
        bars.append(f'<p>{label} · {number:.2f} t</p>'
                    f'<div style="background:#007160;height:16px;width:{number/peak:.4%}"></div>')
    return f'<h2>{title}</h2>' + ''.join(bars)


if __name__ == "__main__":
    rows = portfolio()
    with open("loan_estimates.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    totals = {name: sum(r["reference_t"] for r in rows if r["vehicle"] == name)
              for _, name, *_ in GROUPS}
    baseline = sum(totals.values())
    masked = sum(r["masked_t"] for r in rows)
    missing = [r for r in rows if r["missing_model"]]
    exposure = sum(r["balance"] for r in missing) / sum(r["balance"] for r in rows)
    print(f"{len(missing)} of {len(rows)} models hidden, {exposure:.1%} of balances")
    print(f"Change: {masked - baseline:+.2f} tonnes ({masked/baseline - 1:+.1%})")
    print(totals, baseline, masked)
    report = ('<!doctype html><meta charset="utf-8"><title>Auto loans</title>'
              '<main style="max-width:680px;margin:auto;font:18px system-ui">'
              '<h1>Annual financed CO₂</h1>Synthetic example · tonnes per year'
              + chart("By vehicle type", totals)
              + chart("Effect of missing models", {"Complete": baseline, "Using averages": masked})
              + '</main>')
    Path("loan_charts.html").write_text(report, encoding="utf-8")
