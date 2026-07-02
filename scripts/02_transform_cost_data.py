import pandas as pd

input_file = "data/aws_cost_raw.csv"
output_file = "data/aws_cost_clean.csv"

df = pd.read_csv(input_file)

df["date"] = pd.to_datetime(df["date"])
df["cost"] = pd.to_numeric(df["cost"], errors="coerce")
df["cost"] = df["cost"].round(4)

# df = df[df["cost"] > 0]

df["month"] = df["date"].dt.strftime("%Y-%m")
df["day"] = df["date"].dt.day_name()

df.to_csv(output_file, index=False)

print("Clean cost data saved to", output_file)
print(df.head())
