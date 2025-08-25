from flask import Flask, request
import mysql.connector
import os

app = Flask(__name__)

# Get DB settings from environment variables
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "secret")
DB_NAME = os.getenv("DB_NAME", "myappdb")

def get_db_connection():
    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    return conn

@app.get("/")
def home():
    return "Flask + MySQL App"

@app.get("/add")
def add_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS messages (id INT AUTO_INCREMENT PRIMARY KEY, text VARCHAR(255))")
    cursor.execute("INSERT INTO messages (text) VALUES ('Hello from MySQL!')")
    conn.commit()
    cursor.close()
    conn.close()
    return "Data inserted into MySQL"

@app.get("/show")
def show_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT text FROM messages")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"messages": [row[0] for row in rows]}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

