# 🌍 SEIS — Smart Environmental Intelligence System

> Real-time Air Quality Monitoring and Prediction for Indian Cities  
> Built with Python | Data Science | Machine Learning

---

## 📌 Project Overview

SEIS (Smart Environmental Intelligence System) is an end-to-end 
Python data science project that collects, analyzes, and predicts 
air quality data for 5 major Indian cities in real time.

The project covers the complete data science pipeline — from raw 
API data collection to an interactive Streamlit dashboard with 
a live ML-powered AQI predictor.

---

## 🏙️ Cities Monitored

| City | Region | Coordinates |
|------|--------|-------------|
| Delhi | North | 28.61°N, 77.20°E |
| Mumbai | West | 19.07°N, 72.87°E |
| Pune | West | 18.52°N, 73.85°E |
| Chennai | South | 13.08°N, 80.27°E |
| Kolkata | East | 22.57°N, 88.36°E |

---

## 📊 Syllabus Coverage

| Unit | Topic | Status |
|------|-------|--------|
| Unit I | Data Collection | ✅ Complete |
| Unit II | NumPy & Pandas | ✅ Complete |
| Unit III | Visualization | ✅ Complete |
| Unit IV | EDA | ✅ Complete |
| Unit V | Statistics | ✅ Complete |
| Unit VI | Machine Learning | ✅ Complete |

---

## 🗂️ Project Structure
```
SEIS_Project/
│
├── config/
│   └── settings.py          # Central config — API keys, paths, constants
│
├── data/
│   ├── raw/                 # Raw API responses
│   │   ├── pollution_raw.csv
│   │   ├── weather_raw.csv
│   │   └── scraped_news.csv
│   ├── processed/
│   │   └── master_dataset.csv  # Cleaned merged dataset
│   └── seis.db              # SQLite database
│
├── notebooks/
│   ├── 01_data_collection.ipynb    # Unit I
│   ├── 02_numpy_pandas.ipynb       # Unit II
│   ├── 03_visualization.ipynb      # Unit III
│   ├── 04_eda.ipynb                # Unit IV
│   ├── 05_statistics.ipynb         # Unit V
│   └── 06_machine_learning.ipynb   # Unit VI
│
├── src/
│   ├── collector.py         # API & scraping functions
│   ├── cleaner.py           # Data cleaning functions
│   ├── visualizer.py        # Chart functions
│   ├── models.py            # ML functions
│   └── utils.py             # Helper functions
│
├── models/
│   ├── aqi_predictor.pkl    # Trained Linear Regression model
│   └── scaler.pkl           # StandardScaler for features
│
├── reports/
│   ├── figures/             # 13 saved charts (PNG)
│   └── eda_summary.md       # EDA findings report
│
├── dashboard/
│   └── app.py               # Streamlit interactive dashboard
│
├── .env                     # API keys (not shared)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🔧 Technology Stack

| Category | Library / Tool |
|----------|---------------|
| Data Collection | requests, BeautifulSoup4 |
| Database | SQLite3, SQLAlchemy |
| Data Manipulation | NumPy, Pandas |
| Visualization | Matplotlib, Seaborn, Plotly |
| Statistics | SciPy, Statsmodels |
| Machine Learning | Scikit-learn |
| Dashboard | Streamlit |
| Model Saving | Joblib |
| Environment | Jupyter Notebook |

---

## 🚀 Setup & Installation

### Step 1 — Clone or download the project
```bash
cd Desktop
git clone <your-repo-url>
cd SEIS_Project
```

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Add API Keys
Open `config/settings.py` and add your keys:
```python
OPENWEATHER_KEY = "your-openweathermap-key"
WAQI_TOKEN      = "your-waqi-token"
```

### Step 4 — Run Notebooks in Order
```
jupyter notebook
```
Open notebooks in order: 01 → 02 → 03 → 04 → 05 → 06

### Step 5 — Launch Dashboard
```bash
streamlit run dashboard/app.py
```
Opens at: http://localhost:8501

---

## 📡 Data Sources

| Source | API | Data |
|--------|-----|------|
| WAQI | api.waqi.info | AQI, PM2.5, PM10, NO2 |
| OpenWeatherMap | api.openweathermap.org | Temperature, Humidity, Wind |
| Times of India | Web Scraping | Pollution News Headlines |

---

## 📈 Key Results

| City | AQI | Category |
|------|-----|----------|
| Pune | 232 | 🟣 Very Unhealthy |
| Delhi | 173 | 🔴 Unhealthy |
| Kolkata | 149 | 🟠 Unhealthy for Sensitive |
| Chennai | 123 | 🟠 Unhealthy for Sensitive |
| Mumbai | 73 | 🟡 Moderate |

### Key Findings
- All 5 cities exceed WHO PM2.5 safe limit of 15 µg/m³
- PM2.5 has strongest correlation with AQI (r = 1.0)
- Humidity shows negative correlation with AQI (r = -0.74)
- Pune has highest pollution load score (197.22)

---

## 🤖 Machine Learning Models

| Model | Type | Target | Performance |
|-------|------|--------|-------------|
| Linear Regression | Supervised | AQI value | R² on training data |
| Decision Tree | Classification | Risk level (0-4) | Accuracy score |
| K-Means | Unsupervised | City clusters | 2 groups |

---

## 📊 Dashboard Pages

| Page | Description |
|------|-------------|
| 🏠 Home | AQI overview cards + bar chart |
| 📊 City AQI Overview | Per-city gauge + radar chart |
| 🌡️ Weather Analysis | Temperature + humidity charts |
| 💨 Pollutant Comparison | PM2.5 vs PM10 vs NO2 |
| 🔥 Correlation Analysis | Heatmap + correlation bars |
| 🤖 AQI Predictor | Live ML prediction with sliders |
| ℹ️ About | Project info + tech stack |

---

## 📋 Requirements
```
requests==2.32.5
beautifulsoup4==4.14.3
pandas==2.3.3
numpy==2.4.1
matplotlib==3.10.8
seaborn==0.13.2
scikit-learn==1.8.0
scipy==1.17.0
statsmodels==0.14.6
sqlalchemy==2.0.46
gspread==6.2.1
websockets==16.0
joblib==1.5.3
jupyter
streamlit==1.55.0
plotly==6.6.0
```

---

## 👨‍💻 Author

**Abhishek Singh**  
Introduction to Python for Data Science  
Project: Smart Environmental Intelligence System (SEIS)

---

## 📄 License

This project is built for educational purposes as part of the  
**Introduction to Python for Data Science** course.

---

> *"Data is the new oil — and SEIS refines environmental data  
>  into actionable insights for a cleaner, healthier India."* 🇮🇳