# 📉 Customer Churn Prediction System

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![Streamlit](https://img.shields.io/badge/App-Streamlit-red)
![Status](https://img.shields.io/badge/Project-Completed-green)

An **end-to-end Machine Learning project** that predicts whether a telecom customer is likely to **churn (leave the service) or stay** based on customer demographics, service usage, and billing information.

The project includes **data analysis, machine learning model development, and deployment using Streamlit** for real-time predictions.

---

# 🚀 Project Overview

Customer churn is a major challenge for telecom and subscription-based businesses. Losing customers leads to:

- Revenue loss
- Increased acquisition costs
- Lower customer lifetime value

This project builds a **predictive machine learning system** that helps companies identify customers who are likely to churn so that they can **take preventive actions and improve retention strategies.**

---

# 📊 Dataset

The dataset used is the **Telco Customer Churn Dataset**.

It includes customer attributes such as:

- Gender
- Senior Citizen status
- Partner and Dependents
- Contract type
- Internet and phone services
- Payment methods
- Monthly and total charges
- Customer tenure

### Target Variable

**Churn**

- `1` → Customer leaves the company  
- `0` → Customer stays with the company

Dataset Source:

https://www.kaggle.com/datasets/blastchar/telco-customer-churn

---

# 🧠 Machine Learning Workflow

The project follows a structured **Data Science pipeline**.

## 1️⃣ Data Understanding
- Analyzed dataset structure
- Identified categorical and numerical variables

## 2️⃣ Data Cleaning
- Converted `TotalCharges` to numeric format
- Handled missing values
- Removed inconsistent records

## 3️⃣ Feature Engineering
- Encoded categorical variables
- Prepared dataset for machine learning models

## 4️⃣ Exploratory Data Analysis (EDA)

Analyzed:

- Customer churn distribution
- Impact of contract types
- Relationship between tenure and churn
- Billing patterns
- Service usage behavior

## 5️⃣ Model Training

Multiple machine learning models were trained and compared.

Algorithms used:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- XGBoost

## 6️⃣ Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

The best performing model was selected for deployment.


## Model Performance

| Model | Accuracy |
|------|------|
| Logistic Regression | 80% |
| Decision Tree | 78% |
| Random Forest | 85% |
| KNN | 79% |
| SVM | 83% |
| XGBoost | 86% |

---

## Important Features Influencing Churn

- Contract Type
- Tenure
- Monthly Charges
- Internet Service
- Payment Method

# 🖥️ Streamlit Web Application

The project includes a **Streamlit application (`app.py`)** that allows users to input customer details and receive **instant churn predictions**.

### App Features

✔ Interactive user interface  
✔ Customer demographic inputs  
✔ Service and billing information inputs  
✔ Real-time churn prediction  

---

# 📂 Project Structure


customer-churn-prediction/
│
├── app.py
│ Streamlit web application for churn prediction
│
├── model.pkl
│ Trained machine learning model
│
├── customer-churn-analysis.ipynb
│ Data analysis and model training notebook
│
├── requirements.txt
│ Python dependencies
│
└── README.md
│ Project documentation


---

# ⚙️ Installation

Clone the repository:


git clone https://github.com/Vandanasharma-1/Customer-Churn-Analysis

cd customer-churn-prediction


Install dependencies:


pip install -r requirements.txt


---

# ▶️ Run the Streamlit App


streamlit run app.py


The application will open automatically in your browser.

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit

---

# 📈 Business Impact

This churn prediction system can help businesses:

✔ Identify customers likely to leave  
✔ Improve customer retention strategies  
✔ Reduce revenue loss  
✔ Support data-driven decision making  


## Business Insights

- Customers with **month-to-month contracts** are more likely to churn.
- Customers with **higher monthly charges** show higher churn probability.
- Long-tenure customers are significantly less likely to leave.

These insights can help telecom companies design **better retention strategies**.
---

# 👩‍💻 Author

**Vandana Sharma**

Data Scientist | Machine Learning | AI Enthusiast

Passionate about building **real-world machine learning systems, predictive analytics models, and AI-powered applications that solve business problems.**

---

⭐ If you found this project useful, consider giving it a **star**!
