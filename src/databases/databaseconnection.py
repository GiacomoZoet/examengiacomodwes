import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_ADDON_HOST'),
        user=os.getenv('MYSQL_ADDON_USER'),
        password=os.getenv('MYSQL_ADDON_PASSWORD'),
        database=os.getenv('MYSQL_ADDON_DB'),
        port=os.getenv('MYSQL_ADDON_PORT'),
    )
