# ─── dashboard/app.py ───
# SEIS — Smart Environmental Intelligence System
# Streamlit Dashboard

# NEW (replace with this)
import sys
import os

# ─── Fix path for Streamlit ───
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_PATH)
from config.settings import *

import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
import joblib
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ─── Page Config ───
st.set_page_config(
    page_title = "SEIS Dashboard",
    page_icon  = "🌍",
    layout     = "wide",
    initial_sidebar_state = "expanded"
)

# ─── Custom CSS ───
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1F5C99;
        text-align: center;
        padding: 10px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 20px;
    }
    .metric-card {
        background: #f0f4f8;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ─── Load Data ───
@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df   = pd.read_sql("SELECT * FROM master_data", conn)
    conn.close()
    return df

@st.cache_resource
def load_model():
    model_path  = os.path.join(BASE_DIR, "models", "aqi_predictor.pkl")
    scaler_path = os.path.join(BASE_DIR, "models", "scaler.pkl")
    model  = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    return model, scaler

df            = load_data()
model, scaler = load_model()

# ─── AQI Color Function ───
def aqi_color(aqi):
    if   aqi <= 50  : return "#00e400"
    elif aqi <= 100 : return "#ffff00"
    elif aqi <= 150 : return "#ff7e00"
    elif aqi <= 200 : return "#ff0000"
    elif aqi <= 300 : return "#8f3f97"
    else            : return "#7e0023"

# ════════════════════════════════
# SIDEBAR
# ════════════════════════════════
st.sidebar.image("https://img.icons8.com/fluency/96/globe-earth.png", width=80)
st.sidebar.title("SEIS Navigation")
st.sidebar.markdown("---")

page = st.sidebar.radio("Go to", [
    "🏠 Home",
    "📊 City AQI Overview",
    "🌡️ Weather Analysis",
    "💨 Pollutant Comparison",
    "🔥 Correlation Analysis",
    "🤖 AQI Predictor",
    "ℹ️ About"
])

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Last Updated:** {datetime.now().strftime('%d %b %Y %H:%M')}")
st.sidebar.markdown("**Data Source:** WAQI + OpenWeatherMap")

# ════════════════════════════════
# PAGE 1: HOME
# ════════════════════════════════
if page == "🏠 Home":
    st.markdown('<p class="main-header">🌍 Smart Environmental Intelligence System</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Real-time Air Quality Monitoring for Indian Cities</p>',
                unsafe_allow_html=True)

    st.markdown("---")

    # ─── KPI Metrics ───
    col1, col2, col3, col4, col5 = st.columns(5)

    for col, (_, row) in zip([col1,col2,col3,col4,col5], df.iterrows()):
        color = aqi_color(row["aqi"])
        col.markdown(f"""
        <div style='background:{color}20; border-left:5px solid {color};
                    padding:15px; border-radius:8px; text-align:center'>
            <h4 style='margin:0'>{row['city']}</h4>
            <h2 style='margin:5px 0; color:{color}'>{row['aqi']}</h2>
            <p style='margin:0; font-size:0.8rem'>{row['aqi_category']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ─── AQI Bar Chart ───
    st.subheader("City AQI Comparison")
    fig = px.bar(df, x="city", y="aqi",
                 color="aqi",
                 color_continuous_scale="RdYlGn_r",
                 text="aqi",
                 title="AQI Levels Across 5 Indian Cities")
    fig.add_hline(y=100, line_dash="dash", line_color="orange",
                  annotation_text="Moderate Threshold")
    fig.add_hline(y=200, line_dash="dash", line_color="red",
                  annotation_text="Unhealthy Threshold")
    fig.update_traces(textposition="outside")
    fig.update_layout(height=450, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    # ─── Summary Stats ───
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    col1.metric("Worst City",  df.loc[df["aqi"].idxmax(), "city"],
                f"AQI {df['aqi'].max()}")
    col2.metric("Best City",   df.loc[df["aqi"].idxmin(), "city"],
                f"AQI {df['aqi'].min()}")
    col3.metric("Average AQI", f"{df['aqi'].mean():.0f}",
                f"Std Dev {df['aqi'].std():.0f}")

# ════════════════════════════════
# PAGE 2: CITY AQI OVERVIEW
# ════════════════════════════════
elif page == "📊 City AQI Overview":
    st.title("City AQI Overview")

    # City selector
    selected_city = st.selectbox("Select City", df["city"].tolist())
    city_data     = df[df["city"] == selected_city].iloc[0]

    st.markdown("---")

    # City metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("AQI",         city_data["aqi"])
    col2.metric("PM2.5",       f"{city_data['pm25']} µg/m³")
    col3.metric("PM10",        f"{city_data['pm10']} µg/m³")
    col4.metric("NO2",         f"{city_data['no2']} µg/m³")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Temperature", f"{city_data['temperature']}°C")
    col2.metric("Humidity",    f"{city_data['humidity']}%")
    col3.metric("Wind Speed",  f"{city_data['wind_speed']} m/s")
    col4.metric("Risk Level",  city_data["aqi_category"])

    st.markdown("---")

    # Gauge chart for AQI
    fig = go.Figure(go.Indicator(
        mode  = "gauge+number+delta",
        value = city_data["aqi"],
        title = {"text": f"{selected_city} — AQI Gauge"},
        delta = {"reference": 100},
        gauge = {
            "axis" : {"range": [0, 300]},
            "bar"  : {"color": aqi_color(city_data["aqi"])},
            "steps": [
                {"range": [0,   50],  "color": "#00e400"},
                {"range": [50,  100], "color": "#ffff00"},
                {"range": [100, 150], "color": "#ff7e00"},
                {"range": [150, 200], "color": "#ff0000"},
                {"range": [200, 300], "color": "#8f3f97"},
            ],
            "threshold": {
                "line" : {"color": "black", "width": 4},
                "value": city_data["aqi"]
            }
        }
    ))
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

    # Pollutant radar chart
    categories   = ["PM2.5", "PM10", "NO2", "Humidity", "Wind Speed"]
    values       = [city_data["pm25"], city_data["pm10"],
                    city_data["no2"],  city_data["humidity"],
                    city_data["wind_speed"]]
    fig = go.Figure(go.Scatterpolar(
        r    = values + [values[0]],
        theta= categories + [categories[0]],
        fill = "toself",
        name = selected_city,
        line_color = aqi_color(city_data["aqi"])
    ))
    fig.update_layout(
        polar = dict(radialaxis=dict(visible=True)),
        title = f"{selected_city} — Pollution Radar",
        height= 400
    )
    st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════
# PAGE 3: WEATHER ANALYSIS
# ════════════════════════════════
elif page == "🌡️ Weather Analysis":
    st.title("Weather Analysis")

    col1, col2 = st.columns(2)

    # Temperature chart
    with col1:
        fig = px.bar(df, x="city", y="temperature",
                     color="temperature",
                     color_continuous_scale="Reds",
                     text="temperature",
                     title="Temperature by City (°C)")
        fig.update_traces(texttemplate="%{text:.1f}°C",
                          textposition="outside")
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    # Humidity chart
    with col2:
        fig = px.bar(df, x="city", y="humidity",
                     color="humidity",
                     color_continuous_scale="Blues",
                     text="humidity",
                     title="Humidity by City (%)")
        fig.update_traces(texttemplate="%{text:.1f}%",
                          textposition="outside")
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    # Scatter: Temperature vs AQI
    fig = px.scatter(df, x="temperature", y="aqi",
                     color="city", size="pm25",
                     hover_data=["pm25","humidity","wind_speed"],
                     title="Temperature vs AQI (bubble size = PM2.5)",
                     height=450)
    st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════
# PAGE 4: POLLUTANT COMPARISON
# ════════════════════════════════
elif page == "💨 Pollutant Comparison":
    st.title("Pollutant Comparison")

    # WHO limits
    st.info("WHO Safe Limits: PM2.5 = 15 µg/m³ | PM10 = 45 µg/m³ | NO2 = 25 µg/m³")

    # Grouped bar
    fig = go.Figure()
    fig.add_trace(go.Bar(name="PM2.5", x=df["city"], y=df["pm25"],
                         marker_color="#e74c3c"))
    fig.add_trace(go.Bar(name="PM10",  x=df["city"], y=df["pm10"],
                         marker_color="#e67e22"))
    fig.add_trace(go.Bar(name="NO2",   x=df["city"], y=df["no2"],
                         marker_color="#3498db"))
    fig.add_hline(y=15, line_dash="dot", line_color="#e74c3c",
                  annotation_text="WHO PM2.5 limit")
    fig.add_hline(y=45, line_dash="dot", line_color="#e67e22",
                  annotation_text="WHO PM10 limit")
    fig.add_hline(y=25, line_dash="dot", line_color="#3498db",
                  annotation_text="WHO NO2 limit")
    fig.update_layout(barmode="group",
                      title="PM2.5 vs PM10 vs NO2 by City",
                      height=450)
    st.plotly_chart(fig, use_container_width=True)

    # Data table
    st.subheader("Raw Pollutant Data")
    st.dataframe(df[["city","pm25","pm10","no2","so2","o3",
                      "pollution_load"]].style.highlight_max(
                      color="salmon", axis=0), use_container_width=True)

# ════════════════════════════════
# PAGE 5: CORRELATION ANALYSIS
# ════════════════════════════════
elif page == "🔥 Correlation Analysis":
    st.title("Correlation Analysis")

    numeric_cols = ["aqi","pm25","pm10","no2","temperature",
                    "humidity","wind_speed","pollution_load"]
    corr = df[numeric_cols].corr().round(3)

    # Heatmap
    fig = px.imshow(corr,
                    color_continuous_scale="RdYlGn_r",
                    title="Correlation Heatmap",
                    text_auto=True, aspect="auto",
                    height=500)
    st.plotly_chart(fig, use_container_width=True)

    # Top correlations with AQI
    st.subheader("Top Correlations with AQI")
    aqi_corr = corr["aqi"].drop("aqi").sort_values(ascending=False)
    fig = px.bar(x=aqi_corr.index, y=aqi_corr.values,
                 color=aqi_corr.values,
                 color_continuous_scale="RdYlGn_r",
                 title="Correlation of Variables with AQI",
                 height=400)
    fig.add_hline(y=0, line_color="black")
    st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════
# PAGE 6: AQI PREDICTOR
# ════════════════════════════════
elif page == "🤖 AQI Predictor":
    st.title("AQI Predictor — ML Model")
    st.markdown("Enter environmental values to predict AQI:")

    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        pm25  = st.slider("PM2.5 (µg/m³)",  0.0, 300.0, 50.0, 1.0)
        pm10  = st.slider("PM10 (µg/m³)",   0.0, 300.0, 60.0, 1.0)

    with col2:
        no2   = st.slider("NO2 (µg/m³)",    0.0, 200.0, 20.0, 1.0)
        temp  = st.slider("Temperature (°C)", 10.0, 45.0, 28.0, 0.5)

    with col3:
        hum   = st.slider("Humidity (%)",   10.0, 100.0, 50.0, 1.0)
        wind  = st.slider("Wind Speed (m/s)", 0.0, 20.0, 2.0, 0.5)

    st.markdown("---")

    if st.button("Predict AQI", type="primary", use_container_width=True):
        input_data = pd.DataFrame([{
            "pm25"       : pm25,
            "pm10"       : pm10,
            "no2"        : no2,
            "temperature": temp,
            "humidity"   : hum,
            "wind_speed" : wind
        }])

        scaled    = scaler.transform(input_data)
        predicted = model.predict(scaled)[0]
        category  = aqi_category(predicted)
        color     = aqi_color(predicted)

        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        col1.metric("Predicted AQI", f"{predicted:.0f}")
        col2.metric("Category",      category)
        col3.metric("Risk Level",
                    "Low" if predicted<=100 else
                    "Medium" if predicted<=200 else "High")

        # Gauge
        fig = go.Figure(go.Indicator(
            mode  = "gauge+number",
            value = predicted,
            title = {"text": "Predicted AQI"},
            gauge = {
                "axis" : {"range": [0, 300]},
                "bar"  : {"color": color},
                "steps": [
                    {"range": [0,   50],  "color": "#00e400"},
                    {"range": [50,  100], "color": "#ffff00"},
                    {"range": [100, 150], "color": "#ff7e00"},
                    {"range": [150, 200], "color": "#ff0000"},
                    {"range": [200, 300], "color": "#8f3f97"},
                ]
            }
        ))
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)

        # Health advice
        st.markdown("---")
        st.subheader("Health Advisory")
        if   predicted <= 50:
            st.success("Air quality is GOOD. Safe for all activities!")
        elif predicted <= 100:
            st.info("Air quality is MODERATE. Unusually sensitive people should limit outdoor activity.")
        elif predicted <= 150:
            st.warning("UNHEALTHY for sensitive groups. Reduce prolonged outdoor exertion.")
        elif predicted <= 200:
            st.error("UNHEALTHY. Everyone should limit outdoor activity.")
        else:
            st.error("VERY UNHEALTHY / HAZARDOUS. Avoid all outdoor activity!")

# ════════════════════════════════
# PAGE 7: ABOUT
# ════════════════════════════════
elif page == "ℹ️ About":
    st.title("About SEIS")
    st.markdown("""
    ## Smart Environmental Intelligence System

    SEIS is an end-to-end Python data science project that monitors
    real-time air quality across 5 major Indian cities.

    ### Data Sources
    - **WAQI API** — Real-time AQI, PM2.5, PM10, NO2 data
    - **OpenWeatherMap API** — Temperature, humidity, wind speed

    ### Cities Monitored
    Mumbai | Delhi | Pune | Chennai | Kolkata

    ### Technology Stack
    | Component | Technology |
    |---|---|
    | Data Collection | requests, BeautifulSoup |
    | Data Storage | SQLite, Pandas |
    | Visualization | Matplotlib, Seaborn, Plotly |
    | Statistics | SciPy, Statsmodels |
    | Machine Learning | Scikit-learn |
    | Dashboard | Streamlit |

    ### Units Covered
    - Unit I   — Data Collection
    - Unit II  — NumPy & Pandas
    - Unit III — Visualization
    - Unit IV  — EDA
    - Unit V   — Statistics
    - Unit VI  — Machine Learning

    ---
    **Project:** Introduction to Python for Data Science
    """)
    # ─── Footer ───
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 15px;'>
    <p style='color: #888; font-size: 0.85rem;'>
        Made  by <strong>Abhishek Singh</strong>
    </p>
    <p style='color: #aaa; font-size: 0.75rem;'>
        SEIS — Smart Environmental Intelligence System |
        Introduction to Python for Data Science
    </p>
</div>
""", unsafe_allow_html=True)