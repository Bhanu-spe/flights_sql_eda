import csv
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from urllib.parse import quote_plus


load_dotenv()


user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
host = os.getenv("MYSQL_HOST")
database = os.getenv("MYSQL_DB")

password = quote_plus(password)


engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}/{database}")

df = pd.read_csv('goibibo_flights_data.csv')

df.to_sql('flights', con=engine, index=False,if_exists='replace')

print("Data uploaded successfully!")
