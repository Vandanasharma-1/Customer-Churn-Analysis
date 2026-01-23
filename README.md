Telco Customer Churn Analysis & Prediction
📌 Project Overview
This project addresses the critical business challenge of Customer Churn in the telecommunications industry. Using a dataset of over 7,000 customers, I performed an end-to-end data science workflow—from rigorous data cleaning and exploratory data analysis (EDA) to building a high-performance machine learning pipeline.

The goal is to identify "at-risk" customers and understand the underlying reasons for their departure to drive data-backed retention strategies.

🛠️ Technical Workflow
1. Data Cleaning & Preprocessing
Handling Inconsistencies: Identified and removed 11 rows where Total Charges were missing and Tenure was 0, as these represented illogical data points.

Data Type Correction: Converted Total Charges from object to float to enable numerical analysis.

Missing Value Imputation: Managed high volumes of missing data in Churn Category (5,163 entries) by labeling them as 'no reason' (representing active customers) and filling missing Offer data with 'None'.

2. Exploratory Data Analysis (EDA)
Feature Association: Calculated Cramer’s V statistics to measure the strength of association between categorical variables and the target churn variable.

Predictive Indicators: Discovered through marginal boxplot visualizations that Tenure Months and Monthly Charges are among the strongest predictors of churn.

Interactive Visualization: Developed sunburst charts to visualize churn reasons across different service categories (Phone Service, Internet Service, etc.).

3. Machine Learning & Modeling
Feature Engineering: Implemented automated pipelines using ColumnTransformer for:

Encoding: One-Hot Encoding for low-cardinality categorical data and Ordinal Encoding for ranked features.

Scaling: StandardScaler and MinMaxScaler for normalization.

Algorithm Selection: Trained and compared multiple classifiers:

Logistic Regression

Random Forest

XGBoost

CatBoost

Optimization: Utilized GridSearchCV to optimize hyperparameters and an Ensemble Voting Classifier to maximize predictive stability.

📊 Business Insights & Recommendations
Competitor Threat: Analysis showed that the leading cause of churn for users with Fiber Optic and Unlimited Data plans is competitor offers. The company should consider price matching or value-added services for these segments.

Staff Quality: "Attitude" and "Dissatisfaction" emerged as the second largest drivers of churn. Recommendation: Improve customer service training and recruitment quality.

Segment Targeting: Single customers without dependents are statistically more likely to churn. Current marketing is effective for families but needs adaptation for individual users.

🚀 Key Libraries Used
Data Science: Pandas, NumPy, SciPy, Statsmodels

Machine Learning: Scikit-Learn, XGBoost, CatBoost, Imbalanced-Learn (SMOTE)

Visualization: Plotly, Seaborn, Matplotlib

Explainability: SHAP (for model interpretability)

📈 Results
The final model provides a robust framework for identifying high-risk customers, allowing for targeted intervention through specific marketing offers (Offer A/B) which have shown higher retention potential for long-tenure users.
