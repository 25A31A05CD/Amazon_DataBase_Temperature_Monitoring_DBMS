import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.graph_objects as go

# Page setup
st.set_page_config(page_title="Data Center Live Dashboard", layout="wide")

st.title("🏭 Data Center Live Monitoring Dashboard")
st.markdown("Real-time simulation of BMS/EPMS data — Temperature, Voltage, Current, and Humidity.")

# Initialize empty DataFrame for live data
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Time", "Temperature", "Voltage", "Current", "Humidity"])

# Function to simulate sensor readings
def generate_data():
    t = pd.Timestamp.now().strftime("%H:%M:%S")
    temp = np.random.normal(25, 1.5)       # °C
    voltage = np.random.normal(230, 5)     # Volts
    current = np.random.normal(60, 2)      # Amps
    humidity = np.random.normal(45, 3)     # %
    return {"Time": t, "Temperature": temp, "Voltage": voltage, "Current": current, "Humidity": humidity}

# Layout
placeholder = st.empty()

for _ in range(200):  # simulate 200 data updates
    new_data = generate_data()
    st.session_state.data = pd.concat(
        [st.session_state.data, pd.DataFrame([new_data])], ignore_index=True
    )

    # Keep only the latest 50 points for display
    df = st.session_state.data.tail(50)

    # Create live charts
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=df["Time"], y=df["Temperature"], mode="lines+markers", name="Temperature (°C)"))
    fig.add_trace(go.Scatter(x=df["Time"], y=df["Voltage"], mode="lines+markers", name="Voltage (V)"))
    fig.add_trace(go.Scatter(x=df["Time"], y=df["Current"], mode="lines+markers", name="Current (A)"))
    fig.add_trace(go.Scatter(x=df["Time"], y=df["Humidity"], mode="lines+markers", name="Humidity (%)"))

    fig.update_layout(
        title="Live BMS/EPMS Sensor Readings",
        xaxis_title="Time",
        yaxis_title="Values",
        legend_title="Metrics",
        template="plotly_dark",
        height=500,
    )

    # Update dashboard
    with placeholder.container():
        st.plotly_chart(fig, use_container_width=True)

        # Live metrics display
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("🌡 Temperature (°C)", f"{new_data['Temperature']:.2f}")
        col2.metric("⚡ Voltage (V)", f"{new_data['Voltage']:.2f}")
        col3.metric("🔌 Current (A)", f"{new_data['Current']:.2f}")
        col4.metric("💧 Humidity (%)", f"{new_data['Humidity']:.2f}")

    time.sleep(1)  # update every second
