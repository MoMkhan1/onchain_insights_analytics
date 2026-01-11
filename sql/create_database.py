# ============================================================
# create_database.py
# ============================================================
# This script reads the blockchain transaction CSV and saves it
# into a SQLite database for easy querying and dashboard use.
# ============================================================

import sqlite3
import pandas as pd
import os

# -----------------------------
# 1. File and database paths
# -----------------------------
data_file = os.path.join("..", "data", "transactions.csv")  # CSV path
db_file = "onchain_data.db"  # SQLite database file

# -----------------------------
# 2. Load the transaction data
# -----------------------------
try:
    df = pd.read_csv(data_file)
    print(f"✅ Transactions CSV loaded successfully from {data_file}")
except Exception as e:
    print(f"❌ Failed to load CSV: {e}")
    print("Please make sure 'transactions.csv' exists in the data folder.")
    exit()

# -----------------------------
# 3. Connect to SQLite database
# -----------------------------
conn = sqlite3.connect(db_file)
cursor = conn.cursor()
print(f"✅ SQLite database created (or opened if exists) at {db_file}")

# -----------------------------
# 4. Create 'transactions' table
# -----------------------------
# We replace the table if it already exists to ensure fresh data
df.to_sql("transactions", conn, if_exists="replace", index=False)
print("✅ Transactions table created successfully in SQLite database")

# -----------------------------
# 5. Verify by fetching 5 rows
# -----------------------------
cursor.execute("SELECT * FROM transactions LIMIT 5;")
rows = cursor.fetchall()
print("\nSample data from database:\n")
for row in rows:
    print(row)

# -----------------------------
# 6. Close the database connection
# -----------------------------
conn.close()
print("\n✅ Database connection closed. SQL setup complete.")
