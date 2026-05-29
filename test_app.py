from flask import Flask, app, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    if request.method == "POST":
        username = request.form('username')
        email = request.form('email')
        password = request.form('password')
        
        cursor.execute("INSERT INTO user (username, email, password) VALUES (%s, %s, %s)")
        
    return render_template("index.html")

@app.route('/user/<username>')
def show_user(username):
    return f"Hei på deg, {username}!" 

if __name__ == '__main__':
    app.run()
