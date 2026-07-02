import pandas as pd

df = pd.read_csv("reports/total_cost_by_service.csv")

recommendations = []

for _, row in df.iterrows():
    service = row["service"]
    cost = row["total_cost"]

    if "EC2" in service:
        recommendation = "Stop idle EC2 instances, use Reserved Instances or Savings Plans."

    elif "S3" in service:
        recommendation = "Move old data to Glacier and enable Lifecycle policies."

    elif "RDS" in service:
        recommendation = "Resize database instances and stop unused databases."

    elif "Lambda" in service:
        recommendation = "Optimize function memory and execution time."

    else:
        recommendation = "Review service usage regularly."

    recommendations.append([service, cost, recommendation])

rec_df = pd.DataFrame(
    recommendations,
    columns=["service", "total_cost", "recommendation"]
)

rec_df.to_csv(
    "reports/cost_optimization_recommendations.csv",
    index=False
)

print(rec_df)
