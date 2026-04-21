import streamlit as st
import pandas as pd
import numpy as np
import joblib
import sklearn as sk
# --- PAGE CONFIG ---
st.set_page_config(page_title=str(sk.__version__), page_icon="🌊")
def load_model():
    # Replace 'model.pkl' with your actual model file path
    # For now, we simulate a model prediction
    try:
        with open('model.pkl', 'rb') as f:
            return joblib.load(f)
    except FileNotFoundError:
        return None

model = load_model()


rainfall = st.slider("Rainfall (mm)", 0.0, 300.0, 200.0)
temp = st.slider("Temperature (°C)", -10.0, 141.0, 25.0)
humidity = st.slider("Humidity (%)", 0, 488, 50)


def prepare_input():
    # Initialize all One-Hot columns to 0
    data = {
        'Tavg': temp,
        'RH_avg': humidity,
        'RR': rainfall
    }
    return pd.DataFrame([data])

input_df = prepare_input()

st.title("🌊 Flood Occurrence Prediction" )
st.markdown("""
This application predicts the likelihood of a flood based on local environmental and geological factors. 
Adjust the parameters in the sidebar to see the risk assessment.
""")

st.subheader("Current Input Summary")
st.write(input_df)

if st.button("Analyze Flood Risk"):
    if model:
        prediction = model.predict(input_df)
        proba      = model.predict_proba(input_df)
        st.write(prediction)
        st.write(proba)

    else:
        # Mock logic if no model file is found
        st.warning("No `model.pkl` found. Displaying simulation logic...")
        if rainfall > 200 and soil_type == "Clay":
            st.error("⚠️ Simulation: High Flood Risk due to high rainfall and non-porous soil.")
        else:
            st.info("✅ Simulation: Conditions appear stable.")

# --- VISUALIZATION ---
st.divider()
st.info("Tip: Urban land cover and Clay soil types generally increase runoff and flood risk.")
