from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

import sqlite3

app = Flask(__name__)
app.secret_key = "8403nnfe923434muf24"

def get_database():
    conn = sqlite3.connect("database.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

#hompe page route

@app.route("/")
def home():
    return render_template("home.html")


#sign up page route

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        fName = request.form["fName"]
        lName = request.form["lName"]
        email = request.form["email"]
        password = request.form["password"]
        about = request.form["about"]

        hashed = generate_password_hash(password)
        conn=get_database()
        conn.execute("INSERT INTO ACCOUNT (email, fName, lName, about, password) VALUES (?,?,?,?, ?)",(email, fName, lName, about, hashed))
        conn.commit()
        conn.close()
        return redirect(url_for("home"))

    return render_template("signup.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_database()
        user = conn.execute(
            "SELECT accountID, password FROM ACCOUNT WHERE email = ?",
            (email,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user[1], password):
            session['accountID'] = user[0]
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid email or password.")

    return render_template('login.html')


if __name__ == "__main__":  
    app.run (debug= True)






