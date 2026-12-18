import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="college_db"
    )
    if connection.is_connected():
        print("Connected to MySQL Server version:", connection.server_info)
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        db_name = cursor.fetchone()
        print("Active Database:", db_name[0])
        cursor.close()
        connection.close()
        print("MySQL connection closed")
except Error as err:
    print("Database connection error:", err)
