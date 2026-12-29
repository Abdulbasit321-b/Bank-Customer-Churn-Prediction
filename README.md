# Bank Customer Churn Prediction

## Project Overview
This project uses machine learning to predict whether a bank customer is likely to leave the bank or remain a customer.

The aim is to help banks identify customers at risk of leaving and support better customer-retention decisions.

## Dataset
The project uses a bank customer dataset containing 10,000 records.

The dataset includes customer information such as age, geography, credit score, account balance, and activity status.

## Tools and Technologies
- Python
- Pandas
- Scikit-learn
- Jupyter Notebook
- Streamlit
- Joblib

## Data Preparation
- Checked for missing values and duplicates.
- Removed unnecessary customer identification columns.
- Encoded categorical features.
- Scaled numerical features.
- Split the data into training and testing sets.

## Machine Learning Models
The following models were trained and evaluated:

1. Logistic Regression
2. Random Forest Classifier
3. Balanced Random Forest Classifier

The Balanced Random Forest model was selected because it improved the detection of customers who left the bank.

## Model Performance

| Metric | Churn Class |
|---|---:|
| Precision | 61% |
| Recall | 60% |
| F1-score | 60% |

Overall accuracy: **84%**

## Web Application
The project includes a Streamlit application where users can enter customer information and receive a churn prediction.

## How to Run Locally

Install the required libraries:

`pip install -r requirements.txt`

Run the application:

`streamlit run app.py`

## Author
Aspiring Data Scientist | Python | Data Analytics | Machine Learning
