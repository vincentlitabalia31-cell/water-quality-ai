import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from explain import explain_water

# Load model
model = joblib.load("model/model.pkl")

st.set_page_config(page_title="Water AI System", layout="wide")

st.title("💧 Water Quality AI System")
st.markdown("AI-based prediction of water potability with chemical reasoning")

# Sidebar inputs
st.sidebar.header("Water Parameters")

ph = st.sidebar.number_input("pH", 0.0, 14.0, 7.0)
hardness = st.sidebar.number_input("Hardness", 0.0, 500.0, 150.0)
solids = st.sidebar.number_input("Solids", 0.0, 2000.0, 500.0)
chloramines = st.sidebar.number_input("Chloramines", 0.0, 20.0, 7.0)
sulfate = st.sidebar.number_input("Sulfate", 0.0, 600.0, 300.0)
conductivity = st.sidebar.number_input("Conductivity", 0.0, 1000.0, 400.0)
organic_carbon = st.sidebar.number_input("Organic Carbon", 0.0, 30.0, 10.0)
trihalomethanes = st.sidebar.number_input("Trihalomethanes", 0.0, 120.0, 60.0)
turbidity = st.sidebar.number_input("Turbidity", 0.0, 10.0, 3.0)

# Input display
input_data = pd.DataFrame([{
    "ph": ph,
    "Hardness": hardness,
    "Solids": solids,
    "Chloramines": chloramines,
    "Sulfate": sulfate,
    "Conductivity": conductivity,
    "Organic_carbon": organic_carbon,
    "Trihalomethanes": trihalomethanes,
    "Turbidity": turbidity
}])

st.subheader("📊 Input Data")
st.dataframe(input_data)

# Simple visualization
df = pd.read_csv("data/water_potability.csv")

fig, ax = plt.subplots()
sns.histplot(df["ph"], bins=20, kde=True, ax=ax)
st.pyplot(fig)

# Prediction
if st.button("🔬 Predict Water Quality"):

    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)[0]

    safe = proba[1] * 100
    unsafe = proba[0] * 100

    st.subheader("🧪 Result")

    if prediction == 1:
        st.success("SAFE WATER ✅")
        st.metric("Confidence", f"{safe:.2f}%")
    else:
        st.error("UNSAFE WATER ❌")
        st.metric("Confidence", f"{unsafe:.2f}%")

    st.subheader("🔬 Explanation")

    explanation = explain_water(
        ph, hardness, solids, chloramines,
        sulfate, conductivity, organic_carbon,
        trihalomethanes, turbidity
    )

    st.write(explanation)