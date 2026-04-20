from flask import Flask, request
import sqlite3

app = Flask(__name__)

app.secret_key = "12345"

def get_db():
    return sqlite3.connect("users.db")

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = get_db()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    result = conn.execute(query).fetchone()

    if result:
        return "Login successful"
    else:
        return "Login failed"

@app.route('/user')
def user():
    user_id = request.args.get('id')

    conn = get_db()

    query = f"SELECT * FROM users WHERE id = {user_id}"
    data = conn.execute(query).fetchone()

    return str(data)

app.run(debug=True)
