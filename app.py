
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.weather_api import get_karachi_weather
from agents.consensus_engine import ConsensusEngine

st.set_page_config(
    page_title="AquaMind AI",
    page_icon="💧",
    layout="wide"
)

# --------------------------------
# HEADER
# --------------------------------

st.title("💧 AquaMind AI")
st.subheader("Karachi Predictive Water Intelligence Network")

st.write(
    "Neighborhood-level waterlogging risk monitoring "
    "powered by ANIA Multi-Agent Intelligence."
)

st.divider()

# --------------------------------
# WEATHER API DATA
# --------------------------------

st.subheader("🌦️ Karachi Live Weather")

weather = get_karachi_weather()

if weather:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Live Temperature",
        f"{weather['temperature']} °C"
    )

    col2.metric(
        "Current Rain",
        f"{weather['rain']} mm"
    )

    col3.metric(
        "Humidity",
        f"{weather['humidity']}%"
    )

    st.caption(
        f"Weather data time: {weather['time']} | Source: Open-Meteo"
    )

else:
    st.error("Weather data unavailable.")

st.divider()

# --------------------------------
# NEIGHBORHOODS
# --------------------------------

neighborhoods = [
    "Gulshan-e-Iqbal",
    "North Nazimabad",
    "Saddar",
    "Korangi",
    "Clifton"
]

# --------------------------------
# USER INPUTS
# --------------------------------

st.sidebar.header("🌧️ Risk Input Settings")

rainfall_mode = st.sidebar.radio(
    "Select Rainfall Source",
    ["Manual Input", "Live Weather API"]
)

if rainfall_mode == "Manual Input":

    rainfall = st.sidebar.slider(
        "Rainfall (mm)",
        min_value=0,
        max_value=200,
        value=60
    )

    rainfall_source = "Manual Input"

else:

    if weather:
        rainfall = weather["rain"]

        st.sidebar.success(
            f"API Rainfall: {rainfall} mm"
        )

        rainfall_source = "Open-Meteo API"

    else:
        rainfall = 0
        rainfall_source = "API unavailable - fallback 0 mm"

        st.sidebar.error(
            "Weather API unavailable"
        )

# --------------------------------
# NEIGHBORHOOD REPORT INPUTS
# --------------------------------

st.sidebar.divider()

st.sidebar.subheader("📍 Neighborhood Reports")

selected_neighborhood = st.sidebar.selectbox(
    "Select Karachi Area",
    neighborhoods
)

reports_by_area = {}

for area in neighborhoods:

    if area == selected_neighborhood:

        reports_by_area[area] = st.sidebar.slider(
            f"Waterlogging Reports - {area}",
            min_value=0,
            max_value=100,
            value=15,
            key=f"reports_{area}"
        )

    else:

        reports_by_area[area] = st.sidebar.number_input(
            f"Reports - {area}",
            min_value=0,
            max_value=100,
            value=5,
            step=1,
            key=f"reports_{area}"
        )

# --------------------------------
# ANIA CONSENSUS ENGINE
# --------------------------------

engine = ConsensusEngine()

neighborhood_results = []

for area in neighborhoods:

    area_result = engine.analyze(
        rainfall=rainfall,
        reports=reports_by_area[area]
    )

    neighborhood_results.append({
        "Neighborhood": area,
        "Rainfall (mm)": rainfall,
        "Citizen Reports": reports_by_area[area],
        "Risk Score": area_result["consensus_score"],
        "Risk Level": area_result["final_risk_level"],
        "Disagreement": area_result["disagreement"],
        "Verification": area_result["verification_status"]
    })

zones = pd.DataFrame(neighborhood_results)

# --------------------------------
# SELECTED AREA ANALYSIS
# --------------------------------

selected_result = zones[
    zones["Neighborhood"] == selected_neighborhood
].iloc[0]

risk_score = selected_result["Risk Score"]
risk_level = selected_result["Risk Level"]

# --------------------------------
# MAIN DASHBOARD METRICS
# --------------------------------

st.subheader(
    f"🌧️ Risk Monitoring: {selected_neighborhood}"
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Rainfall Input",
    f"{rainfall} mm"
)

col2.metric(
    "Citizen Reports",
    int(selected_result["Citizen Reports"])
)

col3.metric(
    "Final Risk Score",
    f"{risk_score:.1f}/100"
)

st.caption(
    f"Rainfall source: {rainfall_source}"
)

st.divider()

# --------------------------------
# MULTI AGENT INTELLIGENCE
# --------------------------------

st.subheader("🧠 ANIA Multi-Agent Intelligence")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Rainfall Agent",
    engine.analyze(
        rainfall,
        reports_by_area[selected_neighborhood]
    )["rainfall_agent_score"]
)

col2.metric(
    "Citizen Agent",
    engine.analyze(
        rainfall,
        reports_by_area[selected_neighborhood]
    )["citizen_agent_score"]
)

col3.metric(
    "Agent Disagreement",
    selected_result["Disagreement"]
)

st.metric(
    "ANIA Consensus Score",
    risk_score
)

st.write("### Final Risk Assessment")

if risk_level == "LOW":
    st.success("LOW RISK")

elif risk_level == "MEDIUM":
    st.info("MEDIUM RISK")

elif risk_level == "HIGH":
    st.warning("HIGH RISK")

else:
    st.error("CRITICAL RISK")

st.write(
    "**Verification Status:** "
    + selected_result["Verification"]
)

st.divider()

# --------------------------------
# NEIGHBORHOOD RISK TABLE
# --------------------------------

st.subheader("📍 Karachi Neighborhood Risk Assessment")

st.dataframe(
    zones,
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# RISK VISUALIZATION
# --------------------------------

fig = px.bar(
    zones,
    x="Neighborhood",
    y="Risk Score",
    color="Risk Level",
    title="Neighborhood-wise Waterlogging Risk",
    range_y=[0, 100],
    text="Risk Score"
)

fig.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------------------
# SYSTEM INFORMATION
# --------------------------------

st.divider()

st.subheader("⚙️ System Intelligence")

st.write(
    "**Architecture:** Adaptive Neighborhood Intelligence Architecture (ANIA)"
)

st.write("**Active Agents:**")
st.write("- Rainfall Intelligence Agent")
st.write("- Citizen Intelligence Agent")
st.write("- Consensus Engine")

st.write(
    "**Decision Mechanism:** Evidence Fusion + Disagreement Detection"
)

st.warning(
    "Prototype note: Risk scores use illustrative rule-based logic. "
    "They are not validated real-world flood predictions. "
    "Open-Meteo current rain is not accumulated daily rainfall. "
    "Neighborhood reports are manually entered demonstration inputs."
)
