# SEIS Project — EDA Summary Report

## Dataset Overview
- Cities analyzed  : 5
- Variables        : 19
- Data source      : WAQI API + OpenWeatherMap

## Key Findings

### Air Quality
- Worst city  : Pune (AQI = 232)
- Best city   : Mumbai (AQI = 73)
- Mean AQI    : 150.00
- All 5 cities exceed WHO PM2.5 safe limit of 15 ug/m3

### Correlations
- PM2.5 vs AQI    : r = 1.000 (strong positive)
- PM10  vs AQI    : r = 0.827 (strong positive)
- Wind  vs AQI    : r = 0.245
- Humidity vs AQI : r = -0.740

### Outliers Detected
- Pune  : AQI = 232 (Very Unhealthy)
- Delhi : AQI = 173 (Unhealthy)

### WHO Limit Violations
- PM2.5 > 15 ug/m3 : 5/5 cities
- PM10  > 45 ug/m3 : 5/5 cities
- NO2   > 25 ug/m3 : 1/5 cities
