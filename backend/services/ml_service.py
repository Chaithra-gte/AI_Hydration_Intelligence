import joblib
import pandas as pd
import os
import numpy as np

class MLService:
    def __init__(self):
        self.reg_model_path = 'backend/models/hydration_regressor.joblib'
        self.clf_model_path = 'backend/models/hydration_classifier.joblib'
        self.reg_model = None
        self.clf_model = None
        self._load_models()

    def _load_models(self):
        if os.path.exists(self.reg_model_path):
            self.reg_model = joblib.load(self.reg_model_path)
        if os.path.exists(self.clf_model_path):
            self.clf_model = joblib.load(self.clf_model_path)

    def predict(self, data: dict):
        if not self.reg_model or not self.clf_model:
            return None
        
        # Prepare features in the exact same order as training
        features = [
            'age', 'gender', 'weight', 'height', 'bmi', 'steps', 
            'workout_duration', 'sweat_level', 'sleep_hours', 
            'caffeine_intake', 'temperature', 'humidity', 
            'history_7_days_avg'
        ]
        
        # Calculate BMI if not provided or to ensure accuracy
        if 'weight' in data and 'height' in data:
            data['bmi'] = data['weight'] / ((data['height'] / 100) ** 2)
            
        input_data = pd.DataFrame([data])[features]
        
        target_intake = self.reg_model.predict(input_data)[0]
        risk_class = self.clf_model.predict(input_data)[0]
        
        risk_map = {0: "Low", 1: "Medium", 2: "High"}
        
        # Additional logic for tips (AI pseudo-generative)
        tips = self._generate_tips(data, target_intake, risk_map[risk_class])
        
        # Calculate score (0-100)
        # Score based on how history compares to target
        ratio = data['history_7_days_avg'] / target_intake
        hydration_score = min(100, max(0, ratio * 100))
        
        return {
            "target_intake_ml": round(target_intake, 0),
            "hydration_score": round(hydration_score, 1),
            "dehydration_risk": risk_map[risk_class],
            "tips": tips,
            "next_drink": {
                "amount_ml": 250 if hydration_score < 90 else 150,
                "time": "In 30 minutes" if hydration_score < 80 else "In 1 hour"
            },
            "debug": {
                "input_features": data,
                "raw_regression": float(target_intake),
                "raw_classification": int(risk_class)
            }
        }

    def _generate_tips(self, data, target, risk):
        tips = []
        if risk == "High":
            tips.append("CRITICAL: You are significantly under-hydrated. Drink 500ml immediately.")
        if data['temperature'] > 30:
            tips.append("High ambient temperature detected. Increase intake to compensate for heat stress.")
        if data['workout_duration'] > 60:
            tips.append("Long workout detected. Consider adding electrolytes to your water.")
        if data['caffeine_intake'] > 300:
            tips.append("High caffeine intake can be diuretic. Balance with extra water.")
        if data['sweat_level'] > 0.7:
            tips.append("Heavy sweating reported. Focus on frequent small sips.")
        
        if not tips:
            tips.append("You are doing great! Maintain your current hydration pace.")
        
        return tips

# Singleton instance
ml_service = MLService()
