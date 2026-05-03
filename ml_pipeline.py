import pandas as pd
from sqlalchemy import create_engine
import xgboost as xgb
from sklearn.preprocessing import LabelEncoder
import os
from dotenv import load_dotenv
import shap
import numpy as np

# 1. Connect to the Cloud Data Warehouse
print("🔌 Connecting to Database...")
load_dotenv()
engine = create_engine(os.getenv("SUPABASE_DB_URL"))

# 2. Extract Data
print("📥 Pulling latest customer data...")
df = pd.read_sql("SELECT * FROM customer_data", engine)

# 3. Transform & Preprocess Data
print("🧹 Cleaning data and engineering features...")
# The Kaggle dataset has a sneaky blank space in 'totalcharges' for new customers
df['totalcharges'] = pd.to_numeric(df['totalcharges'].replace(' ', ''), errors='coerce').fillna(0)

# Convert categorical text into numbers so XGBoost can understand them
le = LabelEncoder()
categorical_cols = ['gender', 'partner', 'dependents', 'phoneservice', 'multiplelines', 
                    'internetservice', 'onlinesecurity', 'onlinebackup', 'deviceprotection', 
                    'techsupport', 'streamingtv', 'streamingmovies', 'contract', 
                    'paperlessbilling', 'paymentmethod']

for col in categorical_cols:
    df[col] = le.fit_transform(df[col].astype(str))

# Convert target variable to 1s (Churn) and 0s (Stay)
df['churn'] = df['churn'].map({'Yes': 1, 'No': 0})

# 4. Train the XGBoost Engine
print("🧠 Training Predictive Engine...")
# We use tenure, monthly charges, and contract type as they are strong indicators of churn
features = ['tenure', 'monthlycharges', 'totalcharges', 'contract', 'paymentmethod', 'internetservice', 'techsupport']
X = df[features]
y = df['churn']

model = xgb.XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=4, random_state=42)
model.fit(X, y)

# 5. Score Active Customers & Calculate Business Impact
# ... (Keep everything above Step 5 the same) ...

# 5. Score Active Customers & Calculate Business Impact
print("🎯 Scoring active customers for revenue risk...")
active_customers = df[df['churn'] == 0].copy()

# Predict the probability (0.0 to 1.0)
churn_probabilities = model.predict_proba(active_customers[features])[:, 1]
active_customers['churn_risk_score'] = churn_probabilities
active_customers['revenue_at_risk'] = active_customers['monthlycharges'] * 12

# ---> NEW: SHAP Explainability Engine <---
print("🔍 Generating Explainable AI (SHAP) Insights...")
explainer = shap.TreeExplainer(model)
# Calculate SHAP values for all active customers
shap_values = explainer.shap_values(active_customers[features])

# Find the feature that pushed the churn risk up the most for each individual person
top_feature_indices = np.argmax(shap_values, axis=1)
top_features = [features[i] for i in top_feature_indices]

# Translate the raw column names into executive-friendly business reasons
feature_name_mapping = {
    'tenure': 'Short Tenure History',
    'monthlycharges': 'High Monthly Bill',
    'totalcharges': 'High Total Cost',
    'contract': 'Month-to-Month Contract Risk',
    'paymentmethod': 'Payment Method Friction',
    'internetservice': 'Internet Service Type',
    'techsupport': 'Lack of Tech Support'
}
active_customers['top_risk_factor'] = [feature_name_mapping.get(f, f) for f in top_features]


# 6. Load Predictions back to Data Warehouse
print("🚀 Writing predictions and insights back to the cloud...")
# Add the new 'top_risk_factor' column to the database export
predictions_df = active_customers[['customerid', 'churn_risk_score', 'revenue_at_risk', 'monthlycharges', 'contract', 'top_risk_factor']]

predictions_df.to_sql('daily_churn_predictions', engine, if_exists='replace', index=False)

print("✅ ML Pipeline Complete! The business dashboard is ready.")