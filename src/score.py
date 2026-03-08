import os
import pandas as pd

# Load monthly processed dataset
df = pd.read_csv("data/processed/macro_dataset.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# --- Basic signals/features ---

# 1) Yield curve inversion flag
df["yield_curve_inverted"] = (df["yield_curve"] < 0).astype(int)

# 2) Inflation: 12-month % change (CPI level -> YoY %)
df["inflation_yoy_pct"] = df["inflation"].pct_change(12) * 100

# 3) Unemployment: 12-month change (percentage points)
df["unemployment_chg_12m"] = df["unemployment"] - df["unemployment"].shift(12)

# 4) Industrial production: 12-month % change (level -> YoY %)
df["indpro_yoy_pct"] = df["industrial_production"].pct_change(12) * 100

# 5) Credit spreads: z-score (rolling 10-year window = 120 months)
window = 120
df["credit_spreads_z"] = (
    (df["credit_spreads"] - df["credit_spreads"].rolling(window).mean())
    / df["credit_spreads"].rolling(window).std()
)

# --- Simple composite risk score (v1) ---
# Higher = more stress / later cycle (very rough on purpose for MVP)
df["risk_score_v1"] = (
    (df["yield_curve_inverted"] * 1.0)
    + (df["credit_spreads_z"].clip(-3, 3).fillna(0) * 0.6)
    + (df["unemployment_chg_12m"].fillna(0) * 0.3)
)

def classify_regime(row):

    if row["yield_curve_inverted"] == 1 and row["unemployment_chg_12m"] > 0:
        return "Recession"

    if row["indpro_yoy_pct"] > 2 and row["unemployment_chg_12m"] <= 0:
        return "Expansion"

    if row["indpro_yoy_pct"] < 1 and row["unemployment_chg_12m"] > 0:
        return "Slowdown"

    return "Recovery"


df["macro_regime"] = df.apply(classify_regime, axis=1)

# Save
os.makedirs("data/processed", exist_ok=True)
out_path = "data/processed/macro_scored.csv"
df.to_csv(out_path, index=False)

print(f"Saved scored dataset: {out_path}")
print("Latest row preview:")
print(df.tail(1)[[
    "date",
    "yield_curve",
    "yield_curve_inverted",
    "inflation_yoy_pct",
    "unemployment_chg_12m",
    "indpro_yoy_pct",
    "credit_spreads",
    "credit_spreads_z",
    "risk_score_v1"
]])