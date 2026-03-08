# Macro Regime Engine
![Macro Regime Timeline](reports/assets/regime_timeline_chart.png)

### Automated Macroeconomic Signal Pipeline

A Python-based macroeconomic research engine that ingests FRED data,
computes macro signals, classifies economic regimes, and generates
automated reports and visualizations.

## Data Sources
FRED (Federal Reserve Economic Data)

## Indicators
- 10Y–2Y Yield Curve
- Unemployment Rate
- CPI Inflation
- Industrial Production
- Credit Spreads

## Signals
- Yield curve inversion
- Credit spread z-score
- Unemployment trend
- Industrial production growth

## Regime Model
The system classifies the economy into four regimes:

- Expansion
- Slowdown
- Recession
- Recovery

## Pipeline
The entire system runs via:

python src/run_pipeline.py

## Architecture

src/
- ingest.py → pulls macro data from FRED
- clean.py → aligns and prepares datasets
- score.py → computes macro signals and regime classification
- report.py → generates reports and charts
- run_pipeline.py → executes the full pipeline

data/
- raw/ → raw macro datasets
- processed/ → cleaned dataset and signals

reports/
- latest_report.txt
- archive/
- assets/ → generated charts

## Outputs
Reports:
reports/latest_report.txt
reports/archive/

## Example Outputs

### Macro Risk Score
![Risk Score Chart](reports/assets/risk_score_chart.png)

### Yield Curve (10Y–2Y)
![Yield Curve Chart](reports/assets/yield_curve_chart.png)

### Macro Regime Timeline
![Regime Timeline](reports/assets/regime_timeline_chart.png)

Charts:
reports/assets/
- risk_score_chart.png
- yield_curve_chart.png
- regime_timeline_chart.png

## Skills Demonstrated

- Python data engineering
- API data ingestion (FRED)
- Time series analysis
- Macroeconomic signal modeling
- Regime classification systems
- Automated research pipelines
- Data visualization