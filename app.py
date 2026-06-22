import streamlit as st
import numpy as np
import pandas as pd

# 1. Title and Description
st.set_page_config(page_title="Oil Production DCA Tool", page_icon="🛢️", layout="centered")
st.title("🛢️ Oil Well Decline Curve Analysis (DCA)")
st.write("Calculate and forecast production profiles using **Arps' Hyperbolic Decline Equation**.")

st.markdown("---")

# 2. Input Parameters Section
st.header("📋 Well Performance Inputs")
col1, col2 = st.columns(2)

with col1:
    qi = st.number_input("Initial Production Rate, qi (bbl/day):", min_value=1.0, value=500.0, step=10.0)
    di = st.slider("Nominal Initial Decline Rate, di (% per year):", min_value=1.0, max_value=99.0, value=25.0) / 100.0

with col2:
    b = st.slider("Hyperbolic Decline Constant, b (Arps parameter):", min_value=0.0, max_value=1.0, value=0.5, step=0.1)
    years = st.slider("Forecast Duration (Years):", min_value=1, max_value=20, value=10)

# Convert annual decline rate to a monthly basis for smoother graphing
di_monthly = di / 12.0
months = np.arange(0, (years * 12) + 1)

# 3. Arps' Mathematical Logic
# Formula: q(t) = qi / (1 + b * di * t)**(1/b)
production_rates = []
for t in months:
    if b == 0: # Exponential decline case
        qt = qi * np.exp(-di_monthly * t)
    else: # Hyperbolic / Harmonic decline case
        qt = qi / ((1.0 + b * di_monthly * t) ** (1.0 / b))
    production_rates.append(qt)

# 4. Generate Dataframe
df = pd.DataFrame({
    "Month": months,
    "Year": np.round(months / 12, 2),
    "Production Rate (bbl/day)": production_rates
})

st.markdown("---")

# 5. Interactive Output Visualization
st.header("📈 Production Forecast Chart")
st.line_chart(data=df, x="Year", y="Production Rate (bbl/day)")

# 6. Show Summary Insights
st.subheader("📊 Key Metrics Summary")
st.write(f"• **Initial Output:** {qi:,.1f} bbl/day")
st.write(f"• **Estimated Output at Year {years}:** {production_rates[-1]:,.1f} bbl/day")