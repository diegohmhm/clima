API_KEY = "65e4b17a81a022bfe9ada1095c342922" #esta apikey se dejo en el proyecto para que se descargue el proyecto y funcione de manera local
# Lista de ciudades que quieres extraer
CITIES = ["Lima", "Cusco", "Arequipa"]
url = f"http://api.openweathermap.org/data/2.5/weather?q={CITIES}&appid={API_KEY}"

from sqlalchemy import create_engine

MYSQL_CONN = "mysql+pymysql://root:Diego10_@localhost/clima_etl"
engine = create_engine(MYSQL_CONN)

