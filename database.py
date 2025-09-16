import psycopg2

def get_connection():
    conn = psycopg2.connect(
        dbname="fastapi_projects",
        user="postgres",
        password="Daniel123",
        host="localhost",
        port="5432"
    )
    return conn
