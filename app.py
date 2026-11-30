from flask import Flask, render_template, request, session
import sqlite3

app = Flask(__name__)
app.secret_key = "8403nnfe923434muf24"

#hompe page route

@app.route("/")
def home():
    return render_template("home.html")


if __name__ == "__main__":  
    app.run (debug= True)


