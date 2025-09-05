🌍 Air Quality Index (AQI) Predictor

This project predicts the Air Quality Index (AQI) using machine learning models. Since the dataset’s AQI values were unreliable, the AQI was recalculated using US EPA pollutant breakpoints.
The experiments compare Linear Regression, Random Forest, and XGBoost to evaluate their ability to predict AQI accurately.

*Setup*

Dataset: Global Air Quality Dataset (global_air_quality_dataset.csv)

AQI Calculation:

    Custom calculation (calc.py) using US EPA breakpoints    
    Pollutants considered: PM2.5, PM10, O₃, NO₂, SO₂, CO    
    AQI = max of all individual pollutant AQIs

Features:

    Pollutants (PM2.5, PM10, NO₂, SO₂, CO, O₃)    
    Meteorological factors (Temperature, Humidity, Wind Speed)

Training:

    Split: 80% training / 20% testing
    Metrics: MAE, RMSE, R²

*Correlation Analysis*

Correlation of pollutants with AQI:

    AQI                 1.000
    O₃ (ppb)            0.633
    PM2.5 (µg/m³)       0.589
    PM10 (µg/m³)        0.020
    NO₂ (ppb)           0.017
    Wind Speed (m/s)    0.013
    Temperature (°C)   -0.004
    Humidity (%)       -0.010
    SO₂ (ppb)          -0.011
    CO (ppm)           -0.027
![AQI correlation](images/aqi_dist.jpeg)

Observations:

    O₃ and PM2.5 are the strongest AQI predictors.   
    Other pollutants (e.g., CO, SO₂) have little correlation.

Models Compared:

    Linear Regression
    Random Forest Regressor
    XGBoost Regressor


Resutls:

| Model             | MAE ↓ | RMSE ↓ | R² ↑  |
| ----------------- | ----- | ------ | ----- |
| Linear Regression | 21.81 | 26.53  | 0.727 |
| Random Forest     | 0.59  | 2.62   | 0.997 |
| XGBoost           | 1.02  | 3.21   | 0.996 |

![Model Comparison](images/plot1.jpeg)

Observations:

    Linear Regression: Reasonable baseline (~73% R²), but underfits.
    Random Forest: Best performer (MAE < 1, R² = 0.997).
    XGBoost: Nearly as strong as Random Forest (R² = 0.996), slightly higher error.

Compairson of Models:

| Metric | Linear Regression | Random Forest | XGBoost |
| ------ | ----------------- | ------------- | ------- |
| MAE    | 21.81             | **0.59**      | 1.02    |
| RMSE   | 26.53             | **2.62**      | 3.21    |
| R²     | 0.727             | **0.997**     | 0.996   |

![Metrics](images/model_perf.jpeg)

Key Takeaways:

    Tree-based models dominate linear regression.   
    Random Forest slightly outperforms XGBoost on this dataset.

Conclusions
    
    Recalculating AQI was necessary, as the dataset’s values were inconsistent.
    O₃ and PM2.5 are the strongest drivers of AQI. 
    Random Forest is the most reliable predictor, with near-perfect accuracy.    
    Linear Regression struggles with the nonlinear pollutant–AQI relationship.

Next Steps

    Perform hyperparameter tuning (GridSearchCV).   
    Add more pollutants (e.g., NH₃, Pb if available).   
    Deploy as a Streamlit web app for real-time AQI prediction.   
    Extend to time series forecasting for AQI trends.










    