import pandas as pd
import statsmodels.api as sm

df = pd.read_csv(r"..\data\processed\clean_data.csv")

print("Rows available:", len(df))

# -----------------------------
# Model
# -----------------------------
X = df[[
    "internet_use",
    "power_outage",
    "informal_comp",
    "tax_admin"
]]

X = sm.add_constant(X)
y = df["log_sales_per_worker"]

model = sm.OLS(y, X).fit(cov_type="HC3")

print(model.summary())

with open(r"..\results\tables\regression_results.txt", "w") as f:
    f.write(model.summary().as_text())

print("✅ Regression saved")