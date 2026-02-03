from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import HydrationRequest, HydrationResponse
from ..services.ml_service import ml_service
from ..services.weather_service import WeatherService
import uvicorn

app = FastAPI(title="AI Hydration Intelligence API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "AI Hydration Intelligence API is running", "model_loaded": ml_service.reg_model is not None}

@app.post("/predict", response_model=HydrationResponse)
async def predict_hydration(request: HydrationRequest):
    # 1. Fetch environmental data based on location
    weather = await WeatherService.get_weather(request.location)
    
    # 2. Combine inputs for ML model
    input_data = request.dict()
    input_data['temperature'] = weather['temperature']
    input_data['humidity'] = weather['humidity']
    
    # 3. Get predictions
    prediction = ml_service.predict(input_data)
    
    if not prediction:
        # Fallback if models are not trained yet
        raise HTTPException(status_code=503, detail="ML models are not available. Please run the training script.")
    
    # 4. Add environment data to response
    prediction['environment'] = weather
    
    return prediction

if __name__ == "__main__":
    uvicorn.run("backend.api.main:app", host="0.0.0.0", port=8000, reload=True)
