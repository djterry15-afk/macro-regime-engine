import os
import pandas as pd
import matplotlib.pyplot as plt

# Load scored dataset
df = pd.read_csv("data/processed/macro_scored.csv")
df["date"] = pd.to_datetime(df["date"])

# Get latest row
latest = df.iloc[-1]

# Interpret signals
yield_curve_status = "Inverted" if latest["yield_curve_inverted"] == 1 else "Positive"

if latest["risk_score_v1"] >= 2:
    regime_label = "High Stress / Risk-Off"
elif latest["risk_score_v1"] >= 0.5:
    regime_label = "Moderate Risk / Caution"
else:
    regime_label = "Lower Stress / Expansionary"

# Build report text
report = f"""
Macro Regime Snapshot
=====================

Date: {latest["date"].date()}

Yield Curve: {latest["yield_curve"]:.2f}
Yield Curve Status: {yield_curve_status}

Inflation YoY %: {latest["inflation_yoy_pct"]:.2f}
Unemployment 12M Change: {latest["unemployment_chg_12m"]:.2f}
Industrial Production YoY %: {latest["indpro_yoy_pct"]:.2f}
Credit Spreads: {latest["credit_spreads"]:.2f}
Credit Spread Z-Score: {latest["credit_spreads_z"]:.2f}

Macro Regime: {latest["macro_regime"]}
Risk Score v1: {latest["risk_score_v1"]:.2f}
""".strip()

# Save report
os.makedirs("reports", exist_ok=True)
output_path = "reports/latest_report.txt"

from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d")
archive_path = f"reports/archive/macro_report_{timestamp}.txt"
os.makedirs("reports/archive", exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(report)

print(f"Saved report: {output_path}")
print()
print(report)

with open(archive_path, "w", encoding="utf-8") as f:
    f.write(report)

print(f"Archived report: {archive_path}")

# Create assets folder
os.makedirs("reports/assets", exist_ok=True)

# Load full scored dataset for charts
chart_df = pd.read_csv("data/processed/macro_scored.csv")
chart_df["date"] = pd.to_datetime(chart_df["date"])

# Risk Score Chart
plt.figure(figsize=(10, 5))
plt.plot(chart_df["date"], chart_df["risk_score_v1"])
plt.title("Macro Risk Score Over Time")
plt.xlabel("Date")
plt.ylabel("Risk Score")
plt.axhline(0, linestyle="--")
plt.tight_layout()
plt.savefig("reports/assets/risk_score_chart.png")
plt.close()

# Yield Curve Chart
plt.figure(figsize=(10, 5))
plt.plot(chart_df["date"], chart_df["yield_curve"])
plt.title("10Y-2Y Yield Curve")
plt.xlabel("Date")
plt.ylabel("Spread")
plt.axhline(0, linestyle="--")
plt.tight_layout()
plt.savefig("reports/assets/yield_curve_chart.png")
plt.close()

# Regime Timeline Chart (clean band version)

regime_colors = {
    "Expansion": "#2ecc71",
    "Slowdown": "#f1c40f",
    "Recession": "#e74c3c",
    "Recovery": "#3498db"
}

plt.figure(figsize=(12,3))

for regime, color in regime_colors.items():
    subset = chart_df[chart_df["macro_regime"] == regime]
    plt.scatter(
        subset["date"],
        [regime]*len(subset),
        color=color,
        marker="s",
        s=40
    )

plt.title("Macro Regime Timeline")
plt.xlabel("Date")
plt.ylabel("Regime")
plt.tight_layout()

plt.savefig("reports/assets/regime_timeline_chart.png")
plt.close()

print("Saved charts to reports/assets/")