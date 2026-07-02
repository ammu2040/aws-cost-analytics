import pandas as pd
import sqlite3

csv_file = "data/aws_cost_clean.csv"
db_file = "data/aws_cost.db"

df = pd.read_csv(csv_file)

conn = sqlite3.connect(db_file)

df.to_sql("aws_costs", conn, if_exists="replace", index=False)

conn.close()

print("Data loaded into SQLite database successfully!")
