import pandas as pd
import numpy as np

# Load data
df = pd.read_stata("../data/raw/Egypt-2025-full-data.dta")

# Basic cleaning
df = df.dropna()

# Feature engineering
df["log_sales_per_worker"] = np.log(df["sales"] / df["employees"])

# Save cleaned data
df.to_csv("../data/processed/clean_data.csv", index=False)

print("Data cleaned and saved.")