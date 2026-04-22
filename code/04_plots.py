import matplotlib.pyplot as plt

plt.style.use('seaborn-whitegrid')

labels = ["Digital", "Management"]
values = [0.25, 0.40]

colors = ["#1f77b4", "#ff7f0e"]

plt.bar(labels, values, color=colors)

plt.title("Impact on Productivity", fontsize=14)
plt.ylabel("Coefficient")

plt.savefig("../results/figures/productivity.png", dpi=300)

plt.show()