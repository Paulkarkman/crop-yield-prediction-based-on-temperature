# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 22:13:04 2025

@author: PAULKARKMAN
"""

import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("24RP08422.pkl")

st.title("🌾 Crop Yield Prediction App")
temp = st.number_input("Enter Temperature (°C):")

if st.button("Predict"):
    prediction = model.predict(np.array([[temp]]))
    st.success(f"Predicted Crop Yield: {prediction[0]:.2f} ton /ha")