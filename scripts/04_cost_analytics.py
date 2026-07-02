import sqlite3
import pandas as pd

conn = sqlite3.connect("data/aws_cost.db")

queries = {
    "total_cost_by_service": """
        SELECT service,
               ROUND(SUM(cost),2) AS total_cost
        FROM aws_costs
        GROUP BY service
        ORDER BY total_cost DESC;
    """,

    "daily_cost_trend": """
        SELECT date,
               ROUND(SUM(cost),2) AS daily_cost
        FROM aws_costs
        GROUP BY date
        ORDER BY date;
    """,

    "top_5_expensive_services": """
        SELECT service,
               ROUND(SUM(cost),2) AS total_cost
        FROM aws_costs
        GROUP BY service
        ORDER BY total_cost DESC
        LIMIT 5;
    """,

    "monthly_cost": """
        SELECT month,
               ROUND(SUM(cost),2) AS monthly_cost
        FROM aws_costs
        GROUP BY month
        ORDER BY month;
    """
}

for report_name, query in queries.items():
    df = pd.read_sql_query(query, conn)

    output_file = f"reports/{report_name}.csv"

    df.to_csv(output_file, index=False)

    print(f"\nCreated report: {output_file}")
    print(df)

conn.close()
