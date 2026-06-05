from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

# CREATE DATABASE
def init_db():

    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            votes INTEGER
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM coffee")
    count = cursor.fetchone()[0]

    if count == 0:

        coffees = [
            ('Cold Brew', 0),
            ('Vanilla Latte', 0),
            ('Cappuccino', 0),
            ('Espresso', 0)
        ]

        cursor.executemany(
            "INSERT INTO coffee (name, votes) VALUES (?, ?)",
            coffees
        )

    conn.commit()
    conn.close()

# HOME PAGE
@app.route('/')
def home():

    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffee")

    coffees = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees
    )

# VOTE FUNCTION
@app.route('/vote/<int:id>')
def vote(id):

    conn = sqlite3.connect('coffee.db')
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('home'))

# RUN APPLICATION
if __name__ == '__main__':

    init_db()

    app.run(debug=True)