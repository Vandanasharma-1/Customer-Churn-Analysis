# 📊 Telco Customer Churn: Predictive Analytics & Retention Strategy
> **Turning Raw Data into Revenue Retention Insights**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

---

## 🎯 The Business Challenge
Customer churn is a silent profit killer. For this Telco provider, losing a customer doesn't just mean losing a monthly payment—it means losing the **Customer Lifetime Value (CLTV)** and increasing future acquisition costs. 

This project dives deep into **why** customers leave and builds a machine learning engine to identify "at-risk" individuals before they churn.

## 🚀 Key Executive Insights
* **The Competitor Threat:** Customers on **Fiber Optic** and **Unlimited Data** plans are being successfully poached by competitors.
* **The Human Factor:** Churn isn't just about price; **"Staff Attitude"** and **"Service Dissatisfaction"** are the top non-monetary drivers of attrition.
* **High-Risk Profile:** Single customers without dependents have a significantly higher churn rate compared to families, suggesting a gap in product-market fit for individuals.

---

## 🛠️ The Technical Workflow

### 1. Data Engineering & EDA
* **Association Testing:** Used **Cramer’s V** to identify statistical relationships between categorical features (Contract, Offer, Internet Service) and the Churn target.
* **Visualization:** Created interactive **Sunburst charts** to map the hierarchy of churn reasons across different service categories.
* **Data Cleaning:** Resolved logical inconsistencies in `Total Charges` and engineered features to handle high-cardinality categories.

### 2. Machine Learning Pipeline
I implemented a robust pipeline to ensure the models are production-ready:
* **Preprocessing:** `ColumnTransformer` for automated One-Hot & Ordinal Encoding.
* **Feature Scaling:** Balanced numerical distributions using `StandardScaler`.
* **Handling Imbalance:** Implemented **SMOTE** (Synthetic Minority Over-sampling Technique) to ensure the model doesn't ignore the minority "Churn" class.
* **Ensemble Modeling:** Leveraged a **Voting Classifier** combining **XGBoost**, **CatBoost**, and **Random Forest** for maximum predictive stability.

---

## 📈 Results & Strategic Recommendations

| Driver | Insight | Strategic Action |
| :--- | :--- | :--- |
| **Competitors** | Leading cause for Fiber Optic users. | Launch "Win-Back" campaigns specifically for high-tenure fiber users. |
| **Service Quality** | Attitude/Dissatisfaction issues. | Revision of customer-facing staff training and QA protocols. |
| **Demographics** | Single users churn 2x faster. | Create "Solo-Professional" bundles designed for individual users. |

---

## 📂 Project Structure
```bash
├── customer-churn-analysis.ipynb  # Main Analysis & ML Code
├── data/                          # Raw and Processed Datasets
├── requirements.txt               # Dependencies
└── assets/                        # Visualizations and Plotly exports

🤝 Connect with Me
I am currently looking for Data Science / Analyst roles! If you're interested in how I can turn your data into actionable revenue strategies, let's chat.
