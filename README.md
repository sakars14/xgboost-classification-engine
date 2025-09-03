# XGBoost Classification Engine — Customer Propensity
Predict product uptake likelihood using XGBoost with train/validate/test, feature engineering, and evaluation dashboards.

## Stack
Python (pandas, scikit-learn, xgboost), SQL (duckdb/sqlite), Power BI (optional dashboard).

## Structure
```
src/
  data_prep.py
  train.py
  evaluate.py
configs/
  default.json
data/
  sample_customers.csv  # synthetic
reports/
  metrics.json
```
## Quickstart
```
pip install -r requirements.txt
python src/train.py --config configs/default.json
python src/evaluate.py --model artifacts/model.json
```
