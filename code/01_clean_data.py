import pandas as pd
import numpy as np

# Load data
df = pd.read_stata(r"..\data\raw\Egypt-2025-full-data.dta")

print("Loaded rows:", len(df))

# -----------------------------
# Convert variables correctly
# -----------------------------

# Sales & employees (category → numeric)
df["sales"] = pd.to_numeric(df["d2"].astype(str), errors="coerce")
df["employees"] = pd.to_numeric(df["l1"].astype(str), errors="coerce")

# Internet (Yes/No → 1/0)
df["internet_use"] = df["k6"].map({
    "Yes": 1,
    "No": 0
})

# Innovation (Yes/No → 1/0)
df["innovation"] = df["h1"].map({
    "Yes": 1,
    "No": 0
})

# Already numeric
df["power_outage"] = df["c30_electricity_pos"]
df["informal_comp"] = df["m1a_informal_pos"]
df["tax_admin"] = df["j30_taxadmin_pos"]

# -----------------------------
# Clean data
# -----------------------------
df = df.dropna(subset=["sales", "employees"])
df = df[df["employees"] > 0]
df = df[df["sales"] > 0]

df["log_sales_per_worker"] = np.log(df["sales"] / df["employees"])

# Keep useful variables
clean_df = df[[
    "log_sales_per_worker",
    "internet_use",
    "innovation",
    "power_outage",
    "informal_comp",
    "tax_admin"
]].copy()

clean_df = clean_df.dropna()

# Save
clean_df.to_csv(r"..\data\processed\clean_data.csv", index=False)

print("✅ Clean data saved")
print(clean_df.head())
print("Final rows:", len(clean_df))