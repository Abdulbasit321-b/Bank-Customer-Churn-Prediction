
import streamlit as st
import pandas as pd
import joblib

# Load our trained model and preprocessor
model = joblib.load("bank_churn_model.pkl")
preprocessor = joblib.load("bank_churn_preprocessor.pkl")

# App title
st.title("Bank Customer Churn Prediction")

st.write("Enter customer information to predict whether they may leave the bank.")


st.subheader("Customer Information")

credit_score = st.number_input("Credit Score", 300, 900, 650)

geography = st.selectbox(
    "Geography",
    ["France", "Germany", "Spain"]
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

age = st.number_input("Age", 18, 100, 35)

tenure = st.number_input("Tenure (Years)", 0, 10, 5)

balance = st.number_input("Account Balance", min_value=0.0, value=50000.0)

num_products = st.selectbox(
    "Number of Products",
    [1, 2, 3, 4]
)

has_cr_card = st.selectbox("Has Credit Card?", ["Yes", "No"])

is_active = st.selectbox("Is Active Member?", ["Yes", "No"])

salary = st.number_input(
    "Estimated Salary",
    min_value=0.0,
    value=50000.0
)


if st.button("Predict Churn"):

    customer_data = pd.DataFrame({
        "CreditScore": [credit_score],
        "Geography": [geography],
        "Gender": [gender],
        "Age": [age],
        "Tenure": [tenure],
        "Balance": [balance],
        "NumOfProducts": [num_products],
        "HasCrCard": [1 if has_cr_card == "Yes" else 0],
        "IsActiveMember": [1 if is_active == "Yes" else 0],
        "EstimatedSalary": [salary]
    })

    customer_encoded = preprocessor.transform(customer_data)

    prediction = model.predict(customer_encoded)

    if prediction[0] == 1:
        st.error("This customer is likely to leave the bank.")
    else:
        st.success("This customer is likely to stay with the bank.")

