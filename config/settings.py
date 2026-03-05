# ─── config/settings.py ───
import os
from dotenv import load_dotenv

# ─── Load .env from project root ───
BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dotenv_path = os.path.join(BASE_DIR, ".env")
load_dotenv(dotenv_path)

# ─── API Keys (loaded from .env) ───
OPENWEATHER_KEY = os.getenv("OPENWEATHER_KEY", "")
WAQI_TOKEN      = os.getenv("WAQI_TOKEN", "")

# ─── Paths ───
RAW_DIR   = os.path.join(BASE_DIR, "data", "raw")
PROC_DIR  = os.path.join(BASE_DIR, "data", "processed")
DB_PATH   = os.path.join(BASE_DIR, "data", "seis.db")
FIG_DIR   = os.path.join(BASE_DIR, "reports", "figures")
MODEL_DIR = os.path.join(BASE_DIR, "models")

# ─── Cities ───
CITIES = ["Mumbai", "Delhi", "Pune", "Chennai", "Kolkata"]

CITY_COORDS = {
    "Mumbai" : (19.0760, 72.8777),
    "Delhi"  : (28.6139, 77.2090),
    "Pune"   : (18.5204, 73.8567),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639)
}

# ─── City Mapping (WAQI station names → main city) ───
CITY_MAP = {
    "Delhi"     : "Delhi",
    "Kurla"     : "Mumbai",
    "Pune"      : "Pune",
    "Chennai"   : "Chennai",
    "Ballygunge": "Kolkata"
}

# ─── AQI Category ───
def aqi_category(aqi):
    if   aqi <= 50  : return "Good"
    elif aqi <= 100 : return "Moderate"
    elif aqi <= 150 : return "Unhealthy for Sensitive"
    elif aqi <= 200 : return "Unhealthy"
    elif aqi <= 300 : return "Very Unhealthy"
    else            : return "Hazardous"

# ─── Risk Level (for ML classification) ───
def risk_level(aqi):
    if   aqi <= 50  : return 0
    elif aqi <= 100 : return 1
    elif aqi <= 150 : return 2
    elif aqi <= 200 : return 3
    else            : return 4

# ─── AQI Colors for plots ───
AQI_COLORS = {
    "Good"                    : "#00e400",
    "Moderate"                : "#ffff00",
    "Unhealthy for Sensitive" : "#ff7e00",
    "Unhealthy"               : "#ff0000",
    "Very Unhealthy"          : "#8f3f97",
    "Hazardous"               : "#7e0023"
}

# ─── WHO Safe Limits (µg/m³) ───
WHO_LIMITS = {
    "pm25": 15,
    "pm10": 45,
    "no2" : 25,
    "o3"  : 100,
    "so2" : 40
}

# ─── Verify loading ───
if __name__ == "__main__":
    print(f"BASE_DIR        : {BASE_DIR}")
    print(f"dotenv_path     : {dotenv_path}")
    print(f"WAQI_TOKEN      : '{WAQI_TOKEN}'")
    print(f"OPENWEATHER_KEY : '{OPENWEATHER_KEY}'")
    print(f"Keys loaded     : {'✅' if WAQI_TOKEN and OPENWEATHER_KEY else '❌ Empty!'}")