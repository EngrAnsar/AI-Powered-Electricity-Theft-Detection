import streamlit as st
import numpy as np
import tensorflow as tf

# Load trained model
model = tf.keras.models.load_model("electricity_theft_model.h5")

st.title("⚡ AI Electricity Theft Detection System")

st.write("Upload or enter 24-hour electricity consumption data.")

# Input consumption
data = []

for i in range(24):
    value = st.number_input(f"Hour {i+1} Consumption (kWh)", 0.0, 20.0, 5.0)
    data.append(value)

if st.button("Analyze Consumption"):

    data = np.array(data).reshape(1,24,1)

    prediction = model.predict(data)[0][0]

    st.subheader("Fraud Probability Score")

    st.write(round(float(prediction)*100,2), "%")

    if prediction > 0.5:
        st.error("⚠️ Possible Electricity Theft Detected")
    else:
        st.success("✅ Normal Consumption Pattern")