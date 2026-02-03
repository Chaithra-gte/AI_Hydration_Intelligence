from backend.services.ml_service import ml_service
import asyncio

test_data = {
    'age': 25,
    'gender': 0,
    'weight': 75,
    'height': 180,
    'steps': 10000,
    'workout_duration': 60,
    'sweat_level': 0.6,
    'sleep_hours': 8,
    'caffeine_intake': 150,
    'temperature': 25,
    'humidity': 50,
    'history_7_days_avg': 2000
}

prediction = ml_service.predict(test_data)
print(f"Target Intake: {prediction['target_intake_ml']} ml")
print(f"Hydration Score: {prediction['hydration_score']}%")
print(f"Risk: {prediction['dehydration_risk']}")
print(f"Tips: {prediction['tips']}")
