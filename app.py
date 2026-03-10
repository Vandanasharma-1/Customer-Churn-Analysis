import streamlit as st
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title("Customer Churn Prediction System")
st.write("Predict whether a telecom customer will **churn or stay** based on service and billing information.")

st.sidebar.header("Customer Information")

# User Inputs
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
SeniorCitizen = st.sidebar.selectbox("Senior Citizen", [0, 1])
Partner = st.sidebar.selectbox("Has Partner?", ["Yes", "No"])
Dependents = st.sidebar.selectbox("Has Dependents?", ["Yes", "No"])
tenure = st.sidebar.slider("Tenure (Months)", 0, 72, 12)

PhoneService = st.sidebar.selectbox("Phone Service", ["Yes", "No"])
InternetService = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])

Contract = st.sidebar.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

PaperlessBilling = st.sidebar.selectbox("Paperless Billing", ["Yes", "No"])

PaymentMethod = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer",
        "Credit card"
    ],
)

MonthlyCharges = st.sidebar.slider("Monthly Charges", 0, 150, 70)
TotalCharges = st.sidebar.slider("Total Charges", 0, 10000, 2000)

# Convert inputs to dataframe
input_data = pd.DataFrame({
    "gender": [gender],
    "SeniorCitizen": [SeniorCitizen],
    "Partner": [Partner],
    "Dependents": [Dependents],
    "tenure": [tenure],
    "PhoneService": [PhoneService],
    "InternetService": [InternetService],
    "Contract": [Contract],
    "PaperlessBilling": [PaperlessBilling],
    "PaymentMethod": [PaymentMethod],
    "MonthlyCharges": [MonthlyCharges],
    "TotalCharges": [TotalCharges]
})

st.subheader("Customer Data")
st.write(input_data)

# Prediction Button
if st.button("Predict Churn"):

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("This customer is likely to **CHURN**.")
    else:
        st.success("This customer is likely to **STAY**.")

st.markdown("---")
st.markdown("Built with ❤️ using **Streamlit & Machine Learning**")