# etl.py
import requests
import pandas as pd
from config.config import API_KEY, CITIES
from database import insert_weather_data
from export import export_to_excel_sheet

def extract_weather(city: str, api_key: str) -> dict:
    """
    Extrae datos del clima desde OpenWeather API.
    """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        weather_data = {
            "city": city,
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"]
        }
        return weather_data
    
    except requests.exceptions.HTTPError as errh:
        print(f"HTTP Error ({city}): {errh}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Error de conexión ({city}): {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout ({city}): {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Error en la petición ({city}): {err}")
    
    return None

def run_etl():
    print("Iniciando ETL...")
    
    for city in CITIES:
        data = extract_weather(city, API_KEY)
        if data:
            insert_weather_data(data)
            df = pd.DataFrame([data])
            export_to_excel_sheet(df, city)

        else:
            print(f"No se obtuvieron datos para {city}")

if __name__ == "__main__":
    run_etl()
