from datetime import datetime

def transform_weather(data):
    transformed = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "description": data["weather"][0]["description"],
        "datetime_utc": datetime.utcfromtimestamp(data["dt"])
    }
    return transformed

def transform_weather(data):
    # Si la API devolvió error, evitamos que falle el ETL
    if "cod" in data and data["cod"] != 200:
        print("❌ Error en datos de API:", data)
        return None

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
    }

