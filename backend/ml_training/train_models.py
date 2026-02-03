import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

def generate_synthetic_data(num_samples=5000):
    np.random.seed(42)
    
    data = []
    for _ in range(num_samples):
        age = np.random.randint(18, 80)
        gender = np.random.choice([0, 1]) # 0: Male, 1: Female
        weight = np.random.uniform(45, 120)
        height = np.random.uniform(150, 200)
        bmi = weight / ((height / 100) ** 2)
        
        steps = np.random.randint(0, 20000)
        workout_duration = np.random.randint(0, 150)
        sweat_level = np.random.uniform(0, 1) # 0 to 1 scale
        
        sleep_hours = np.random.uniform(4, 10)
        caffeine_intake = np.random.uniform(0, 800)
        
        temperature = np.random.uniform(5, 45)
        humidity = np.random.uniform(10, 90)
        
        history_7_days_avg = np.random.uniform(1000, 4000)
        
        # Calculate Target Water Intake (ml) based on complex logic (simulate real patterns)
        # Base: 30-40ml per kg
        base_intake = weight * 35
        
        # Adjustments
        activity_adj = (steps / 2000) * 200 + (workout_duration / 30) * 400
        sweat_adj = sweat_level * 600
        env_adj = max(0, (temperature - 20) * 50) + (humidity / 100) * 200
        lifestyle_adj = (caffeine_intake / 100) * 150 - (sleep_hours - 7) * 100
        
        target_intake = base_intake + activity_adj + sweat_adj + env_adj + lifestyle_adj
        target_intake = max(1200, target_intake) # Min intake
        
        # Dehydration Risk
        # Ratio of history vs needed
        ratio = history_7_days_avg / target_intake
        if ratio < 0.6:
            risk = 2 # High
        elif ratio < 0.85:
            risk = 1 # Medium
        else:
            risk = 0 # Low
            
        data.append([
            age, gender, weight, height, bmi, steps, 
            workout_duration, sweat_level, sleep_hours, 
            caffeine_intake, temperature, humidity, 
            history_7_days_avg, target_intake, risk
        ])
        
    columns = [
        'age', 'gender', 'weight', 'height', 'bmi', 'steps', 
        'workout_duration', 'sweat_level', 'sleep_hours', 
        'caffeine_intake', 'temperature', 'humidity', 
        'history_7_days_avg', 'target_intake', 'risk'
    ]
    return pd.DataFrame(data, columns=columns)

def train():
    print("Generating data...")
    df = generate_synthetic_data()
    
    X = df.drop(['target_intake', 'risk'], axis=1)
    y_reg = df['target_intake']
    y_clf = df['risk']
    
    # Train Regression Model
    print("Training Regression Model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)
    reg_model = RandomForestRegressor(n_estimators=100, random_state=42)
    reg_model.fit(X_train, y_train)
    print(f"Regression R2 Score: {reg_model.score(X_test, y_test):.4f}")
    
    # Train Classification Model
    print("Training Classification Model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y_clf, test_size=0.2, random_state=42)
    clf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    clf_model.fit(X_train, y_train)
    print(f"Classification Accuracy: {clf_model.score(X_test, y_test):.4f}")
    
    # Save models
    os.makedirs('backend/models', exist_ok=True)
    joblib.dump(reg_model, 'backend/models/hydration_regressor.joblib')
    joblib.dump(clf_model, 'backend/models/hydration_classifier.joblib')
    print("Models saved to backend/models/")

if __name__ == "__main__":
    train()
