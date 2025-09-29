import streamlit as st
import pandas as pd
import joblib   # ✅ safer than pickle for ML models

# Load the trained model
model = joblib.load("insurance_risk_model.pkl")

st.set_page_config(page_title="Insurance Risk Predictor", page_icon="🚗", layout="centered")

st.title("🚗 Motor Vehicle Insurance Risk Prediction")
st.write("Enter customer details below to predict their risk level.")

# User inputs
age = st.number_input("Age", min_value=18, max_value=100, value=30)
gender = st.selectbox("Gender", ["Male", "Female"])
vehicle_type = st.selectbox("Vehicle Type", ["Sedan", "Truck", "Motorcycle"])
annual_premium = st.number_input("Annual Premium (KSh)", min_value=500.0, max_value=50000.0, value=1500.0)
claim_history = st.number_input("Claim History (number of past claims)", min_value=0, max_value=10, value=0)

# ✅ pass raw strings + numeric values
input_data = pd.DataFrame([{
    "Age": age,
    "Gender": gender,
    "Vehicle_Type": vehicle_type,
    "Annual_Premium": annual_premium,
    "Claim_History": claim_history
}])

# Prediction
if st.button("Predict Risk Level"):
    prediction = model.predict(input_data)[0]

    risk_map = {0: "Low", 1: "Medium", 2: "High"}
    st.success(f"✅ Predicted Risk Level: **{risk_map[prediction]}**")
