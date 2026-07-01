# Air Quality Index Prediction API

FastAPI-based REST API for predicting Air Quality Index (AQI) using multiple machine learning models.

## Features

- **Multiple Model Support**: Choose from 5 different ML models:
  - Decision Tree
  - Linear Regression
  - Gradient Boosting
  - K-Nearest Neighbors (KNN)
  - Random Forest (default)

- **Automatic Scaling**: Input raw air quality measurements - the API automatically normalizes them using the pre-trained scaler
- **Single & Batch Predictions**: Support for both individual and batch predictions
- **Model Selection**: Choose which model to use for each prediction
- **Comprehensive API Documentation**: Auto-generated Swagger UI and ReDoc

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure your trained models are in the `models/` directory:
   - `decision_tree.pkl`
   - `linear_regression.pkl`
   - `gradient_boost.pkl`
   - `knn.pkl`
   - `random_forest.pkl`
   - `scaler.pkl` (required for automatic normalization)

## Running the API

Start the FastAPI server:

```bash
python app.py
```

Or using uvicorn directly:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at: `http://localhost:8000`

## API Endpoints

### Root Endpoint
- **GET** `/` - API information and available endpoints

### Health Check
- **GET** `/health` - Check API health and loaded models

### Available Models
- **GET** `/models` - List all available and loaded models

### Single Prediction
- **POST** `/predict` - Predict AQI for a single sample
**Request Body:**
```json
{
  "PM2_5": 55.5,
  "PM10": 100.2,
  "NO": 25.3,
  "NO2": 40.1,
  "NOx": 65.4,
  "NH3": 15.2,
  "CO": 1.5,
  "SO2": 10.3,
  "O3": 50.2,
  "Benzene": 2.5,
  "Toluene": 8.3,
  "Xylene": 3.2,
  "model": "random_forest"
}
```

**Note**: All values are raw measurements (not normalized). The API will automatically scale them.

**Response:**
**Response:**
```json
{
  "aqi_prediction": 85.5,
  "model_used": "random_forest",
  "status": "success"
}
```

### Batch Prediction
**Request Body:**
```json
{
  "features": [
    [55.5, 100.2, 25.3, 40.1, 65.4, 15.2, 1.5, 10.3, 50.2, 2.5, 8.3, 3.2],
    [75.8, 150.5, 35.7, 55.3, 90.1, 20.5, 2.1, 15.8, 65.3, 3.8, 12.5, 5.1]
  ],
  "model": "gradient_boost"
}
```

**Note**: All values are raw measurements (not normalized). The API will automatically scale them.

**Response:**

**Response:**
```json
{
  "predictions": [85.5, 92.3],
  "model_used": "gradient_boost",
  "count": 2,
  "status": "success"
}
```

## Interactive Documentation

Once the server is running, visit:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Feature Input

**Enter raw measurement values** - the API will automatically normalize them using the pre-trained scaler.

The 12 required features with their typical measurement units:

1. **PM2_5** - Particulate Matter 2.5 (µg/m³) - typical range: 0-500
2. **PM10** - Particulate Matter 10 (µg/m³) - typical range: 0-600
3. **NO** - Nitrogen Monoxide (µg/m³) - typical range: 0-200
4. **NO2** - Nitrogen Dioxide (µg/m³) - typical range: 0-200
5. **NOx** - Nitrogen Oxides (ppb) - typical range: 0-400
6. **NH3** - Ammonia (µg/m³) - typical range: 0-400
7. **CO** - Carbon Monoxide (mg/m³) - typical range: 0-10
8. **SO2** - Sulfur Dioxide (µg/m³) - typical range: 0-80
9. **O3** - Ozone (µg/m³) - typical range: 0-300
10. **Benzene** - Benzene (µg/m³) - typical range: 0-20
11. **Toluene** - Toluene (µg/m³) - typical range: 0-100
12. **Xylene** - Xylene (µg/m³) - typical range: 0-100

## Example Usage with Python

```python
import requests

# Single prediction
url = "http://localhost:8000/predict"
data = {
    "PM2_5": 55.5,
    "PM10": 100.2,
    "NO": 25.3,
    "NO2": 40.1,
    "NOx": 65.4,
    "NH3": 15.2,
    "CO": 1.5,
    "SO2": 10.3,
    "O3": 50.2,
    "Benzene": 2.5,
    "Toluene": 8.3,
    "Xylene": 3.2,
    "model": "random_forest"
}

response = requests.post(url, json=data)
print(response.json())
```

## Example Usage with cURL

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "PM2_5": 55.5,
    "PM10": 100.2,
    "NO": 25.3,
    "NO2": 40.1,
    "NOx": 65.4,
    "NH3": 15.2,
    "CO": 1.5,
    "SO2": 10.3,
    "O3": 50.2,
    "Benzene": 2.5,
    "Toluene": 8.3,
    "Xylene": 3.2,
    "model": "random_forest"
  }'
```

## Error Handling

The API provides informative error messages:

- **404**: Model not found or not loaded
- **400**: Invalid input (e.g., wrong number of features)
- **500**: Internal server error during prediction

## License

MIT License
