"""Rebuild aggregate HR attrition outputs from fictional synthetic data."""
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parent
df=pd.read_csv(ROOT/"data"/"synthetic_hr_data.csv")
summary=df.groupby("department").agg(
    employees=("employee_id","count"),
    attrition_count=("attrition",lambda x:(x=="Yes").sum()),
    attrition_rate=("attrition",lambda x:(x=="Yes").mean()),
    avg_tenure_years=("tenure_years","mean"),
    avg_satisfaction=("satisfaction_score","mean")
).reset_index()
summary.to_csv(ROOT/"outputs"/"department_summary.csv",index=False)
print(summary.to_string(index=False))
print("Overall attrition rate:",(df.attrition=="Yes").mean())
print("This is descriptive group-level analysis, not an employee risk model.")
