# database.py
import pandas as pd
from sqlalchemy import create_engine
from config.config import MYSQL_CONN

# Crear engine de SQLAlchemy
engine = create_engine(MYSQL_CONN)

def insert_weather_data(data: dict, table_name: str = "weather_data"):
    """
    Inserta datos meteorológicos en MySQL.
    
    Args:
        data (dict): Diccionario con las columnas que coincidan con la tabla.
        table_name (str): Nombre de la tabla en MySQL (por defecto 'weather_data').
    """
    # Convertir a DataFrame
    df = pd.DataFrame([data])

    # Mostrar antes de insertar (opcional, para depuración)
    print("DataFrame a insertar:")
    print(df.head())

    # Insertar en MySQL
    df.to_sql(table_name, con=engine, if_exists='append', index=False)
    print(f"Datos insertados correctamente en la tabla '{table_name}'.")

# Ejemplo de uso directo (opcional)
if __name__ == "__main__":
    from config.config import CITY

    example_data = {
        "city": CITY,
        "temperature": 23.5,
        "humidity": 60,
        "weather": "Clear"
    }

    insert_weather_data(example_data)

def export_to_csv(df: pd.DataFrame, city: str):
    filename = f"clima_{city}_{pd.Timestamp.now().date()}.csv"
    df.to_csv(filename, index=False)
    print(f"Datos exportados a {filename}")

def export_to_excel(df: pd.DataFrame, city: str):
    filename = f"clima_{city}_{pd.Timestamp.now().date()}.xlsx"
    df.to_excel(filename, index=False)
    print(f"Datos exportados a {filename}")