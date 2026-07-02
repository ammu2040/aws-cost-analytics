import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("reports/top_5_expensive_services.csv")

plt.figure(figsize=(10,6))
plt.bar(df["service"], df["total_cost"])

plt.xlabel("AWS Service")
plt.ylabel("Cost (USD)")
plt.title("Top 5 AWS Services by Cost")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("reports/top_5_services_cost.png")

print("Chart saved successfully: reports/top_5_services_cost.png")
