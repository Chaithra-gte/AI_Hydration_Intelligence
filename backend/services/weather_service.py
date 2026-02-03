import random

class WeatherService:
    @staticmethod
    async def get_weather(location: str):
        # In a real app, this would call an API like OpenWeatherMap
        # Mocking dynamic weather based on location string hash to keep it consistent-ish
        seed = sum(ord(c) for c in location)
        random.seed(seed)
        
        temp = random.uniform(15, 35) # Default nice range
        humidity = random.uniform(30, 80)
        
        # Add some variation based on "hot" or "cold" keywords if present
        if "hot" in location.lower() or "desert" in location.lower():
            temp += 10
            humidity -= 20
        elif "cold" in location.lower() or "arctic" in location.lower():
            temp -= 20
            humidity += 10
            
        return {
            "temperature": round(temp, 1),
            "humidity": round(max(0, min(100, humidity)), 1),
            "condition": random.choice(["Sunny", "Cloudy", "Rainy", "Clear"]),
            "location": location
        }
