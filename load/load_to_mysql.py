from sqlalchemy import create_engine
from config.config import MYSQL_CONN

def load_weather(df):
    engine = create_engine(MYSQL_CONN)
    df.to_sql("weather_data", engine, if_exists="append", index=False)
