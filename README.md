# 💧 AquaMind AI
### Karachi Predictive Water Intelligence Network

AquaMind AI is a prototype designed to demonstrate neighborhood-level waterlogging risk assessment in Karachi using weather data and citizen reports.

## Features

- Live Karachi weather data through Open-Meteo API.
- Manual or API-based rainfall input.
- Rainfall Intelligence Agent.
- Citizen Intelligence Agent.
- ANIA Consensus Engine.
- Agent disagreement detection and verification alerts.
- Neighborhood-wise risk assessment.
- Interactive Streamlit dashboard.

## Technology Stack

- Python
- Streamlit
- Pandas
- Plotly
- Requests
- Open-Meteo API

## Installation

1. Clone this repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Run the dashboard:

   `streamlit run app.py`

## Project Architecture

- `agents/` — Rainfall, citizen and consensus agents.
- `utils/` — Weather API integration.
- `data/` — Project data.
- `models/` — Model-related files.
- `app.py` — Streamlit dashboard.

## Important Disclaimer

This is an educational prototype. Risk scores use illustrative rule-based logic and are not validated real-world flood predictions. Neighborhood reports are manually entered demonstration inputs.

## Developed for

CodeStorm / Hack Day Karachi

**Project:** AquaMind AI"# AquaMind-AI-2" 
