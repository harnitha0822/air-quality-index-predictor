from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
import joblib
import numpy as np
import pandas as pd
from enum import Enum
import os

# Initialize FastAPI app
app = FastAPI(
    title="Air Quality Index Prediction API",
    description="API for predicting AQI using multiple machine learning models",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model names enumeration
class ModelName(str, Enum):
    DECISION_TREE = "decision_tree"
    LINEAR_REGRESSION = "linear_regression"
    GRADIENT_BOOST = "gradient_boost"
    KNN = "knn"
    RANDOM_FOREST = "random_forest"

# Load all models
models = {}
scaler = None
model_dir = "models"

def load_models():
    """Load all available models from the models directory"""
    global models, scaler
    model_files = {
        "decision_tree": "decision_tree.pkl",
        "linear_regression": "linear_regression.pkl",
        "gradient_boost": "gradient_boost.pkl",
        "knn": "knn.pkl",
        "random_forest": "random_forest.pkl"
    }
    
    for model_name, file_name in model_files.items():
        file_path = os.path.join(model_dir, file_name)
        if os.path.exists(file_path):
            try:
                models[model_name] = joblib.load(file_path)
                print(f"✓ Loaded {model_name}")
            except Exception as e:
                print(f"✗ Failed to load {model_name}: {str(e)}")
        else:
            print(f"✗ Model file not found: {file_path}")
    
    # Load scaler
    scaler_path = os.path.join(model_dir, "scaler.pkl")
    if os.path.exists(scaler_path):
        try:
            scaler = joblib.load(scaler_path)
            print(f"✓ Loaded scaler")
        except Exception as e:
            print(f"✗ Failed to load scaler: {str(e)}")
    else:
        print(f"✗ Scaler file not found: {scaler_path}")

# Request model for prediction
class PredictionRequest(BaseModel):
    PM2_5: float = Field(..., description="PM2.5 concentration (raw value)", ge=0)
    PM10: float = Field(..., description="PM10 concentration (raw value)", ge=0)
    NO: float = Field(..., description="Nitrogen Monoxide concentration (raw value)", ge=0)
    NO2: float = Field(..., description="Nitrogen Dioxide concentration (raw value)", ge=0)
    NOx: float = Field(..., description="Nitrogen Oxides concentration (raw value)", ge=0)
    NH3: float = Field(..., description="Ammonia concentration (raw value)", ge=0)
    CO: float = Field(..., description="Carbon Monoxide concentration (raw value)", ge=0)
    SO2: float = Field(..., description="Sulfur Dioxide concentration (raw value)", ge=0)
    O3: float = Field(..., description="Ozone concentration (raw value)", ge=0)
    Benzene: float = Field(..., description="Benzene concentration (raw value)", ge=0)
    Toluene: float = Field(..., description="Toluene concentration (raw value)", ge=0)
    Xylene: float = Field(..., description="Xylene concentration (raw value)", ge=0)
    model: Optional[ModelName] = Field(
        default=ModelName.RANDOM_FOREST,
        description="Model to use for prediction"
    )

    class Config:
        json_schema_extra = {
            "example": {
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
        }

# Response model
class PredictionResponse(BaseModel):
    aqi_prediction: float
    model_used: str
    status: str

class BatchPredictionRequest(BaseModel):
    features: List[List[float]] = Field(
        ...,
        description="List of feature arrays with raw values [PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene, Xylene]"
    )
    model: Optional[ModelName] = Field(
        default=ModelName.RANDOM_FOREST,
        description="Model to use for prediction"
    )

class BatchPredictionResponse(BaseModel):
    predictions: List[float]
    model_used: str
    count: int
    status: str

# Startup event
@app.on_event("startup")
async def startup_event():
    """Load models on startup"""
    load_models()
    if not models:
        print("WARNING: No models loaded. Please ensure model files exist in the 'models' directory.")

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Air Quality Index Prediction API",
        "version": "1.0.0",
        "available_models": [model.value for model in ModelName],
        "loaded_models": list(models.keys()),
        "endpoints": {
            "predict": "/predict",
            "batch_predict": "/batch-predict",
            "models": "/models",
            "health": "/health"
        }
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "models_loaded": len(models),
        "available_models": list(models.keys()),
        "scaler_loaded": scaler is not None
    }

# Get available models endpoint
@app.get("/models")
async def get_models():
    """Get list of available models"""
    return {
        "available_models": [model.value for model in ModelName],
        "loaded_models": list(models.keys()),
        "model_count": len(models)
    }

# Prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
async def predict_aqi(request: PredictionRequest):
    """
    Predict AQI based on air quality parameters (raw values - will be automatically scaled)
    
    - **PM2_5**: PM2.5 concentration (µg/m³)
    - **PM10**: PM10 concentration (µg/m³)
    - **NO**: Nitrogen Monoxide concentration (µg/m³)
    - **NO2**: Nitrogen Dioxide concentration (µg/m³)
    - **NOx**: Nitrogen Oxides concentration (ppb)
    - **NH3**: Ammonia concentration (µg/m³)
    - **CO**: Carbon Monoxide concentration (mg/m³)
    - **SO2**: Sulfur Dioxide concentration (µg/m³)
    - **O3**: Ozone concentration (µg/m³)
    - **Benzene**: Benzene concentration (µg/m³)
    - **Toluene**: Toluene concentration (µg/m³)
    - **Xylene**: Xylene concentration (µg/m³)
    - **model**: Model to use for prediction (optional, default: random_forest)
    
    Note: Enter raw measurement values - they will be automatically normalized using the pre-trained scaler.
    """
    
    # Convert Enum to plain string key for dict lookup
    model_key = request.model.value if isinstance(request.model, ModelName) else str(request.model)

    # Check if model is loaded
    if model_key not in models:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{model_key}' not found or not loaded. Available models: {list(models.keys())}"
        )
    
    # Check if scaler is loaded
    if scaler is None:
        raise HTTPException(
            status_code=500,
            detail="Scaler not loaded. Cannot normalize input features."
        )
    
    try:
        # Prepare raw features
        features_raw = np.array([[
            request.PM2_5,
            request.PM10,
            request.NO,
            request.NO2,
            request.NOx,
            request.NH3,
            request.CO,
            request.SO2,
            request.O3,
            request.Benzene,
            request.Toluene,
            request.Xylene
        ]])
        
        # Scale the features using the pre-trained scaler
        features_scaled = scaler.transform(features_raw)
        
        # Make prediction
        model = models[model_key]
        prediction = model.predict(features_scaled)[0]
        
        return PredictionResponse(
            aqi_prediction=float(prediction),
            model_used=model_key,
            status="success"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

# Batch prediction endpoint
@app.post("/batch-predict", response_model=BatchPredictionResponse)
async def batch_predict_aqi(request: BatchPredictionRequest):
    """
    Predict AQI for multiple samples (raw values - will be automatically scaled)
    
    - **features**: List of feature arrays with raw values, each containing 12 values in order:
      [PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene, Xylene]
    - **model**: Model to use for prediction (optional, default: random_forest)
    
    Note: Enter raw measurement values - they will be automatically normalized using the pre-trained scaler.
    """
    
    # Convert Enum to plain string key for dict lookup
    model_key = request.model.value if isinstance(request.model, ModelName) else str(request.model)

    # Check if model is loaded
    if model_key not in models:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{model_key}' not found or not loaded. Available models: {list(models.keys())}"
        )
    
    # Check if scaler is loaded
    if scaler is None:
        raise HTTPException(
            status_code=500,
            detail="Scaler not loaded. Cannot normalize input features."
        )
    
    try:
        # Validate feature dimensions
        for i, feature_array in enumerate(request.features):
            if len(feature_array) != 12:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid feature array at index {i}. Expected 12 features, got {len(feature_array)}"
                )
        
        # Prepare raw features
        features_raw = np.array(request.features)
        
        # Scale the features using the pre-trained scaler
        features_scaled = scaler.transform(features_raw)
        
        # Make predictions
        model = models[model_key]
        predictions = model.predict(features_scaled)
        
        return BatchPredictionResponse(
            predictions=[float(pred) for pred in predictions],
            model_used=model_key,
            count=len(predictions),
            status="success"
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Batch prediction failed: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)