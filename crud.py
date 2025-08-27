import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()
# connect to the database server
try:
    conn=mysql.connector.connect(

        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DB")
    )
    mycursor = conn.cursor()
    print("connection established")
except:
    print("connection error")

#CREATE A DATABASE SERVER ON THE DB SERVER
# mycursor.execute('CREATE DATABASE indigo')
# conn.commit()

# CREATE  A TABLE
# mycursor.execute("""
#     CREATE TABLE airport(
#     airport_id INTEGER PRIMARY KEY,
#     code VARCHAR(10) NOT NULL,
#     city VARCHAR(50) NOT NULL,
#     name VARCHAR(255) NOT NULL
# )
# """)
# conn.commit()

# INSERT DATA INTO THE TABLE
# mycursor.execute("""
#     INSERT INTO airport VALUES
#     (1,'DEL','DELHI','IGIA'),
#     (2,'CCU','KOLKATA','NSCA'),
#     (3,'BOM','BOMBAY','CSMA')
#
# """)
# conn.commit()

# SEARCH/RETRIEVE
mycursor.execute("""
    SELECT * FROM airport WHERE airport_id>1
""")
data=mycursor.fetchall()
for i in data:
    print(i[1])

# UPDATE
mycursor.execute("""
    UPDATE airport 
    SET city='MUMBAI'
    WHERE airport_id=3
""")
conn.commit()

# DELETE
mycursor.execute("""
     DELETE FROM airport WHERE airport_id=3
""")
conn.commit()