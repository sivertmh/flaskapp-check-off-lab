import os
from dotenv import load_dotenv, dotenv_values
from flask import Flask, render_template, request
import mysql.connector
from waitress import serve

load_dotenv()

app = Flask(__name__)

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS"),
)

@app.route('/', methods=["GET", "POST"])
def index():
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE id=1")
    db_info = cursor.fetchall()
    
    
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        
        cursor = conn.cursor()
        # Sette inn bruker-data i DB
        cursor.execute("INSERT INTO user (username, email, password) VALUES (%s, %s, %s)", (username, email, password))
        conn.commit()
        conn.close()
        
    return render_template("index.html", db_info=db_info)

@app.route('/user/<name>')
def show_user(name):
    return f"Hei, {name}!"

if __name__ == '__main__':
    #app.run()
    serve(app, host="0.0.0.0", port=8080)
