import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

class DB:
    def __init__(self):
        try:
            self.conn=mysql.connector.connect(
                host=os.getenv("MYSQL_HOST"),
                user=os.getenv("MYSQL_USER"),
                password=os.getenv("MYSQL_PASSWORD"),
                database=os.getenv("MYSQL_DB")
            )
            self.mycursor=self.conn.cursor()
            print("connection established")
        except:
            print("connection error")

    def fetch_city_names(self):

        self.mycursor.execute("""
            SELECT DISTINCT(Source) FROM flights_cleaned
            UNION
            SELECT DISTINCT(Destination) FROM flights_cleaned
        """)
        data=self.mycursor.fetchall()
        city=[]
        for item in data:
            city.append(item[0])
        return city
    def fetch_flights(self,Day,Source,Dest):
        self.mycursor.execute("""
        

                        WITH DAILY_FLIGHTS AS (
                                                
                                                SELECT Airline,Source,Destination,Route,Dep_Time,AVG(Price) AS PRICE FROM flights_cleaned
                                                WHERE dayname((DATE(Date_of_Journey)))=dayname('{}')
                                                GROUP BY Airline,Source,Destination,Route,Dep_Time
                                                HAVING COUNT(*)>(SELECT COUNT(DISTINCT(Date_of_Journey))/7 FROM flights_cleaned))
                        SELECT * FROM DAILY_FLIGHTS        
                        WHERE Source='{}' AND Destination='{}' 
                                        


        """.format(Day,Source,Dest))
        data=self.mycursor.fetchall()
        return data

    def fetch_airlines(self):
        self.mycursor.execute("""
            SELECT Airline FROM flights_cleaned
        """)
        data=self.mycursor.fetchall()
        airlines=[]
        for item in data:
            airlines.append(item[0])

        return airlines

    def busy_city(self):
        self.mycursor.execute("""
            
            SELECT Source,COUNT(*) FROM (SELECT Source FROM flights_cleaned
                                         UNION ALL 
                                         SELECT Destination FROM flights_cleaned) AS t1
            GROUP BY Source
            ORDER BY COUNT(*) DESC
        """)
        data=self.mycursor.fetchall()
        return data

    def daily_airlines(self,airline):
        if airline=='all':

            self.mycursor.execute("""
                SELECT Date_of_Journey,COUNT(*) FROM flights_cleaned
                GROUP BY Date_of_Journey
                ORDER BY Date_of_Journey
            """)
        else:
            self.mycursor.execute("""
                            SELECT Date_of_Journey,COUNT(*) FROM flights_cleaned
                            WHERE Airline='{}'
                            GROUP BY Date_of_Journey
                            ORDER BY Date_of_Journey
                            
                        """.format(airline))
        data=self.mycursor.fetchall()
        return data
    def all_airlines(self):
        self.mycursor.execute("""
            SELECT DISTINCT(Airline) FROM flights_cleaned
        """)
        data=self.mycursor.fetchall()
        airlines=[]
        for item in data:
            airlines.append(item[0])

        return airlines