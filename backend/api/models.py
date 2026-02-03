from pydantic import BaseModel, Field
from typing import List, Optional

class HydrationRequest(BaseModel):
    age: int
    gender: int # 0: Male, 1: Female
    weight: float
    height: float
    steps: int
    workout_duration: int
    sweat_level: float # 0 to 1
    sleep_hours: float
    caffeine_intake: float
    location: str
    history_7_days_avg: float

class NextDrink(BaseModel):
    amount_ml: int
    time: str

class DebugInfo(BaseModel):
    input_features: dict
    raw_regression: float
    raw_classification: int

class HydrationResponse(BaseModel):
    target_intake_ml: float
    hydration_score: float
    dehydration_risk: str
    tips: List[str]
    next_drink: NextDrink
    debug: DebugInfo
    environment: dict
