import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mom@Dad1924",
        database="hotel_db"
    )