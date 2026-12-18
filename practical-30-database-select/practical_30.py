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
        cursor = connection.cursor()
        cursor.execute("SELECT roll_no, name, marks FROM students")
        records = cursor.fetchall()
        print(f"Total rows fetched: {len(records)}")
        for row in records:
            print(f"Roll No: {row[0]} | Name: {row[1]} | Marks: {row[2]}")
        cursor.close()
        connection.close()
except Error as err:
    print("Database query error:", err)
