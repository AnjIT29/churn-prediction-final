import streamlit as st
import joblib
import numpy as np
import pandas as pd

model = joblib.load("final_model.pkl")

st.title("📊 Customer Churn Prediction App")
st.write("Enter customer details to predict churn")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
tenure = st.number_input("Tenure",0,200)
monthly = st.number_input("Monthly Charges",0.0)
total = st.number_input("Total Charges",0.0)

data=np.array([[1 if gender=='Male' else 0, senior, tenure, monthly, total]])
if st.button("Predict"):
    st.success("Prediction: "+ str(model.predict(data)[0]))
