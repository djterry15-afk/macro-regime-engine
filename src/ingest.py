import os
import pandas as pd
from fredapi import Fred
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FRED connection
fred = Fred(api_key=os.getenv("FRED_API_KEY"))

# List of indicators to pull
series_dict = {
    "yield_curve": "T10Y2Y",
    "unemployment": "UNRATE",
    "inflation": "CPIAUCSL",
    "industrial_production": "INDPRO",
    "credit_spreads": "BAMLH0A0HYM2"
}

# Create folder if it doesn't exist
os.makedirs("data/raw", exist_ok=True)

# Pull each indicator
for name, code in series_dict.items():

    print(f"Pulling {name} ({code})...")

    series = fred.get_series(code)
    df = pd.DataFrame(series, columns=[name])

    output_path = f"data/raw/{name}.csv"
    df.to_csv(output_path)

    print(f"Saved: {output_path}")