import pandas as pd
from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/customer_db"
engine = create_engine(DB_URL)

# 1) Create tables
with engine.begin() as conn:
    conn.exec_driver_sql(open("schema.sql", encoding="utf-8").read())

# 2) Read the Kaggle CSV and rename columns
df = pd.read_csv("data/customers.csv")
df.columns = [
    "customer_id", "gender", "senior_citizen", "partner", "dependents", "tenure",
    "phone_service", "multiple_lines", "internet_service", "online_security",
    "online_backup", "device_protection", "tech_support", "streaming_tv",
    "streaming_movies", "contract", "paperless_billing", "payment_method",
    "monthly_charges", "total_charges", "has_left",
]

# 3) Fix types
yes_no = ["partner", "dependents", "phone_service", "paperless_billing", "has_left"]
for col in yes_no:
    df[col] = df[col] == "Yes"
df["senior_citizen"] = df["senior_citizen"] == 1
df["total_charges"] = pd.to_numeric(df["total_charges"], errors="coerce")  # 11 empty values -> NULL

# 4) Insert into PostgreSQL
df.to_sql("customers", engine, if_exists="append", index=False)
print(f"{len(df)} customers loaded into the database.")
