import pandas as pd
from sqlalchemy import create_engine, text
import numpy as np
import os
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("SUPABASE_DB_URL"))

print("🌍 Simulating a new day of real-world customer activity...")

# 1. Pull the current data
df = pd.read_sql("SELECT * FROM customer_data", engine)

# 2. Simulate Time Passing
# Increase tenure by 1 for everyone (1 month has passed)
df['tenure'] = df['tenure'] + 1

# 3. Simulate Customer Behavior (The triggers for our ML model)
# Randomly select 5% of active customers and randomly increase their monthly bill 
# (This simulates them getting off a promo plan, which usually causes churn!)
active_mask = df['churn'] == 'No'
num_to_change = int(len(df[active_mask]) * 0.05)
random_indices = np.random.choice(df[active_mask].index, num_to_change, replace=False)

# Increase their bill by 20%
df.loc[random_indices, 'monthlycharges'] = df.loc[random_indices, 'monthlycharges'] * 1.20

# 4. Push the "updated" reality back to the database
print("☁️ Updating the Data Warehouse with today's activity...")
df.to_sql('customer_data', engine, if_exists='replace', index=False)

print("✅ Daily activity simulated successfully. Ready for ML Pipeline.")