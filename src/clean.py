import os
import pandas as pd

# Raw data folder
raw_path = "data/raw"

# Files to combine
files = {
    "yield_curve": "yield_curve.csv",
    "unemployment": "unemployment.csv",
    "inflation": "inflation.csv",
    "industrial_production": "industrial_production.csv",
    "credit_spreads": "credit_spreads.csv"
}

dataframes = []

for name, filename in files.items():

    path = os.path.join(raw_path, filename)

    df = pd.read_csv(path)

    df.columns = ["date", name]

    df["date"] = pd.to_datetime(df["date"])

    dataframes.append(df)

# Merge all datasets on date
merged_df = dataframes[0]

for df in dataframes[1:]:
    merged_df = pd.merge(merged_df, df, on="date", how="outer")

# Sort by date
merged_df = merged_df.sort_values("date")

# Start dataset when all indicators exist
merged_df = merged_df[merged_df["date"] >= "1996-01-01"]

# ---- Convert to monthly frequency (recommended for macro regimes) ----
merged_df = merged_df.set_index("date")

# Resample to month-end:
# - daily series (yield_curve, credit_spreads): last value in month
# - monthly series: forward-fill within month, then last value
monthly_df = merged_df.resample("ME").last()

# Forward fill remaining gaps (handles monthly series alignment cleanly)
monthly_df = monthly_df.ffill()

# Back to a normal column
monthly_df = monthly_df.reset_index()

# Replace merged_df with the monthly version for saving
merged_df = monthly_df

# Save processed dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/macro_dataset.csv"
merged_df.to_csv(output_path, index=False)

print(f"Saved merged dataset: {output_path}")