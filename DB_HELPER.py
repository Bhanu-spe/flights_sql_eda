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
            SELECT DISTINCT(`from`) FROM flights
            UNION
            SELECT DISTINCT(`to`) FROM flights
        """)
        data=self.mycursor.fetchall()
        city=[]
        for item in data:
            city.append(item[0])
        return city
    def fetch_flights(self,Day,Source,Dest):
        self.mycursor.execute("""
        

                        WITH DAILY_FLIGHTS AS (
                                                
                                                SELECT airline,flight_num,`from`,`to`,dep_time,arr_time FROM flights
                                                WHERE DAYNAME(STR_TO_DATE(`flight date`, '%d-%m-%Y'))=DAYNAME('{}')
                                                GROUP  BY airline,flight_num,`from`,`to`,dep_time,arr_time
                                                HAVING COUNT(*)>=(SELECT COUNT(DISTINCT(`flight date`))/7 FROM flights))
                        SELECT * FROM DAILY_FLIGHTS        
                        WHERE `from`='{}' AND `to`='{}' 
                                        


        """.format(Day,Source,Dest))
        data=self.mycursor.fetchall()
        return data

    def fetch_airlines(self):
        self.mycursor.execute("""
            SELECT airline FROM flights
        """)
        data=self.mycursor.fetchall()
        airlines=[]
        for item in data:
            airlines.append(item[0])

        return airlines

    def busy_city(self):
        self.mycursor.execute("""
            
                            SELECT `from`,COUNT(*) FROM (SELECT `from` FROM flights
                                                                     UNION ALL 
                                                                     SELECT `to` FROM flights) AS t1
                                        GROUP BY `from`
                                        ORDER BY COUNT(*) DESC
        """)
        data=self.mycursor.fetchall()
        return data

    def daily_airlines(self,airline):
        if airline=='all':

            self.mycursor.execute("""
                SELECT `flight date`,COUNT(*) FROM flights
                GROUP BY `flight date`
                ORDER BY STR_TO_DATE(`flight date`, '%d-%m-%Y')
            """)
        else:
            self.mycursor.execute("""
                            SELECT `flight date`,COUNT(*) FROM flights
                            WHERE airline='{}'
                            GROUP BY `flight date`
                            ORDER BY STR_TO_DATE(`flight date`, '%d-%m-%Y')
                            
                        """.format(airline))
        data=self.mycursor.fetchall()
        return data
    def all_airlines(self):
        self.mycursor.execute("""
            SELECT DISTINCT(airline) FROM flights
        """)
        data=self.mycursor.fetchall()
        airlines=[]
        for item in data:
            airlines.append(item[0])

        return airlines