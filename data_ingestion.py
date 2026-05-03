import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# 1. Load the secret database URL from your .env file
load_dotenv()
DB_URL = os.getenv("SUPABASE_DB_URL")

if not DB_URL:
    raise ValueError("No SUPABASE_DB_URL found. Please check your .env file!")

print("🔌 Connecting to Supabase Cloud Database...")
# We use SQLAlchemy to manage the database connection securely
engine = create_engine(DB_URL)

# 2. Read the local Kaggle CSV file
print("📄 Reading local dataset (telco_churn.csv)...")
try:
    df = pd.read_csv('telco_churn.csv')
except FileNotFoundError:
    print("❌ ERROR: Could not find 'telco_churn.csv'. Make sure it is in the exact same folder as this script.")
    exit()

# 3. Clean column names (PostgreSQL prefers lowercase with no spaces)
print("🧹 Cleaning data formatting...")
df.columns = [c.lower().replace(' ', '_') for c in df.columns]

# 4. Push the data to the cloud
print("🚀 Pushing data to the cloud (this might take 1-2 minutes depending on your internet speed)...")
# 'if_exists=replace' means if you run this twice, it overwrites cleanly instead of crashing
df.to_sql('customer_data', engine, if_exists='replace', index=False)

print("✅ Success! Your historical data is now live in your Supabase database.")