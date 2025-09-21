import mysql.connector
from fastapi import HTTPException


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234',  # Your real password here
    'database': 'hr_system',
    'port': 3306,
}

def get_db_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DB connection error: {e}")
