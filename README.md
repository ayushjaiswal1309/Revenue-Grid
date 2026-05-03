# 🕸️ RevenueGrid: Prescriptive Churn Intelligence System

**Live Application:** [https://revenue-grid-szbu8gr838otzvhq8njtdq.streamlit.app/]

## 📌 Executive Summary
RevenueGrid is an end-to-end Decision Analytics platform that transforms static churn predictions into actionable business strategy. By integrating automated machine learning pipelines with explainable AI (SHAP), the system identifies high-risk customer segments and provides account managers with individualized "retention dossiers" to protect annualized revenue.

## 🏗️ System Architecture
The system operates as a decoupled, automated pipeline:
1. **Cloud Data Warehouse (Supabase/PostgreSQL):** Stores live customer demographics and financial logs.
2. **Predictive Engine (XGBoost):** Automated batch inference script that scores active accounts for churn probability.
3. **Explainable AI (SHAP):** Deconstructs the "black box" model to pinpoint the primary churn driver for every account.
4. **Automation Layer (GitHub Actions):** Orchestrates a nightly simulation of customer activity and model retraining.
5. **Business Intelligence UI (Streamlit):** A dual-layered interface featuring a **Portfolio Strategy Simulator** and an **Account Intelligence** diagnostic tool.

## 🚀 Key Features
*   **What-If Simulation:** Interactively model the ROI of discount campaigns on revenue retention.
*   **SHAP Diagnostics:** Real-time extraction of risk factors (e.g., "Month-to-Month Contract Risk") for targeted outreach.
*   **Automated Whale Alerts:** Backend logic to flag high-value accounts (>$1,000 ARR) nearing a critical risk threshold.
