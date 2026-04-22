import pandas as pd
import statsmodels.api as sm

# Load cleaned data
df = pd.read_csv("../data/processed/clean_data.csv")

# Define variables
X = df[["epayment", "etax", "management", "internet_outage"]]
X = sm.add_constant(X)

y = df["log_sales_per_worker"]

# Run regression
model = sm.OLS(y, X).fit()

print(model.summary())