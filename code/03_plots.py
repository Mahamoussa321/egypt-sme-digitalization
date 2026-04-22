import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"..\data\processed\clean_data.csv")

sns.set(style="whitegrid")

plt.figure(figsize=(7,5))

sns.boxplot(
    x="internet_use",
    y="log_sales_per_worker",
    data=df,
    palette=["#d62728", "#1f77b4"]
)

plt.xticks([0,1], ["No Internet", "Uses Internet"])
plt.title("Productivity by Digital Adoption", fontsize=14)
plt.xlabel("")
plt.ylabel("Log Sales per Worker")

plt.tight_layout()
plt.savefig(r"..\results\figures\productivity_internet.png", dpi=300)

plt.show()