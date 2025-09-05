# src/calculate_aqi.py

import pandas as pd

# ===============================
# US EPA AQI Breakpoints
# ===============================
BREAKPOINTS = {
    "PM2.5 (µg/m³)": [
        (0.0, 12.0, 0, 50),
        (12.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150),
        (55.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300),
        (250.5, 500.4, 301, 500),
    ],
    "PM10 (µg/m³)": [
        (0, 54, 0, 50),
        (55, 154, 51, 100),
        (155, 254, 101, 150),
        (255, 354, 151, 200),
        (355, 424, 201, 300),
        (425, 604, 301, 500),
    ],
    "O3 (ppb)": [
        (0, 54, 0, 50),
        (55, 70, 51, 100),
        (71, 85, 101, 150),
        (86, 105, 151, 200),
        (106, 200, 201, 300),
    ],
    "NO2 (ppb)": [
        (0, 53, 0, 50),
        (54, 100, 51, 100),
        (101, 360, 101, 150),
        (361, 649, 151, 200),
        (650, 1249, 201, 300),
    ],
    "SO2 (ppb)": [
        (0, 35, 0, 50),
        (36, 75, 51, 100),
        (76, 185, 101, 150),
        (186, 304, 151, 200),
        (305, 604, 201, 300),
    ],
    "CO (ppm)": [
        (0.0, 4.4, 0, 50),
        (4.5, 9.4, 51, 100),
        (9.5, 12.4, 101, 150),
        (12.5, 15.4, 151, 200),
        (15.5, 30.4, 201, 300),
    ]
}


# ===============================
# Functions
# ===============================
def calculate_individual_aqi(concentration, breakpoints):
    """Calculate AQI for a single pollutant using linear interpolation."""
    for (C_low, C_high, I_low, I_high) in breakpoints:
        if C_low <= concentration <= C_high:
            return ((I_high - I_low) / (C_high - C_low)) * (concentration - C_low) + I_low
    return None


def calculate_aqi(row):
    """Calculate AQI for a row of pollutant data (take max of all pollutants)."""
    aqi_values = []
    for pollutant, breakpoints in BREAKPOINTS.items():
        if pollutant in row and pd.notna(row[pollutant]):
            aqi = calculate_individual_aqi(row[pollutant], breakpoints)
            if aqi is not None:
                aqi_values.append(aqi)

    return max(aqi_values) if aqi_values else None
