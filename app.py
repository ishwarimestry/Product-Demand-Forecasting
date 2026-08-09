import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("product_demand_model.pkl")

st.set_page_config(
    page_title="Product Demand Forecasting",
    page_icon="📦",
    layout="centered"
)

st.title("📦 Product Demand Forecasting")
st.write("Predict product demand for different companies.")

st.divider()

# Company
company = st.selectbox(
    "Company",
    [
        "Alpha Foods Ltd",
        "Beta Retail",
        "Gamma Mart",
        "Delta Consumer Goods",
        "Omega Stores"
    ]
)

# Product Category
product_category = st.selectbox(
    "Product Category",
    [
        "Beverages",
        "Snacks",
        "Dairy",
        "Personal Care",
        "Household"
    ]
)

# Region
region = st.selectbox(
    "Region",
    [
        "North",
        "South",
        "East",
        "West"
    ]
)

# Numerical inputs
price = st.number_input(
    "Price",
    min_value=0.0,
    value=100.0
)

competitor_price = st.number_input(
    "Competitor Price",
    min_value=0.0,
    value=100.0
)

promotion = st.selectbox(
    "Promotion",
    [0, 1]
)

holiday = st.selectbox(
    "Holiday",
    [0, 1]
)

marketing_spend = st.number_input(
    "Marketing Spend",
    min_value=0.0,
    value=1000.0
)

day_of_week = st.selectbox(
    "Day of Week",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

month = st.number_input(
    "Month",
    min_value=1,
    max_value=12,
    value=1
)

year = st.number_input(
    "Year",
    min_value=2020,
    max_value=2030,
    value=2026
)

day = st.number_input(
    "Day",
    min_value=1,
    max_value=31,
    value=1
)

week = st.number_input(
    "Week",
    min_value=1,
    max_value=53,
    value=1
)

# Prediction
if st.button("🔮 Predict Demand"):

    input_data = pd.DataFrame({
        "Company": [company],
        "Product_Category": [product_category],
        "Region": [region],
        "Price": [price],
        "Competitor_Price": [competitor_price],
        "Promotion": [promotion],
        "Holiday": [holiday],
        "Marketing_Spend": [marketing_spend],
        "DayOfWeek": [day_of_week],
        "Month": [month],
        "Year": [year],
        "Day": [day],
        "Week": [week]
    })

    prediction = model.predict(input_data)

    predicted_demand = max(0, round(prediction[0]))

    st.success(
        f"📦 Predicted Units Sold: {predicted_demand}"
    )