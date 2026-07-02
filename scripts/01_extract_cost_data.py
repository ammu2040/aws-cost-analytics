import boto3
import csv
from datetime import date, timedelta

client = boto3.client("ce", region_name="us-east-1")

end_date = date.today()
start_date = end_date - timedelta(days=30)

response = client.get_cost_and_usage(
    TimePeriod={
        "Start": str(start_date),
        "End": str(end_date)
    },
    Granularity="DAILY",
    Metrics=["UnblendedCost"],
    GroupBy=[
        {
            "Type": "DIMENSION",
            "Key": "SERVICE"
        }
    ]
)

output_file = "data/aws_cost_raw.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "service", "cost", "unit"])

    for result in response["ResultsByTime"]:
        usage_date = result["TimePeriod"]["Start"]

        for group in result["Groups"]:
            service = group["Keys"][0]
            cost = group["Metrics"]["UnblendedCost"]["Amount"]
            unit = group["Metrics"]["UnblendedCost"]["Unit"]

            writer.writerow([usage_date, service, cost, unit])

print(f"Raw cost data saved to {output_file}")
