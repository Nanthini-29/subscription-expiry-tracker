from flask import Flask, render_template, request, redirect
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# Database location
DATABASE = os.path.join("instance", "subscriptions.db")


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_db_connection():
    os.makedirs("instance", exist_ok=True)

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    return conn


# --------------------------------------------------
# CREATE DATABASE TABLE
# --------------------------------------------------

def init_db():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            start_date TEXT NOT NULL,
            expiry_date TEXT NOT NULL,
            amount REAL NOT NULL,
            frequency TEXT NOT NULL,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()


# --------------------------------------------------
# CALCULATE STATUS
# --------------------------------------------------

def get_status(expiry_date):

    today = datetime.today().date()

    expiry = datetime.strptime(
        expiry_date,
        "%Y-%m-%d"
    ).date()

    days_left = (expiry - today).days

    if days_left < 0:
        return "Expired", days_left

    elif days_left <= 7:
        return "Expiring Soon", days_left

    else:
        return "Active", days_left


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

@app.route("/")
def home():

    conn = get_db_connection()

    subscriptions = conn.execute(
        "SELECT * FROM subscriptions ORDER BY expiry_date ASC"
    ).fetchall()

    conn.close()

    subscription_list = []

    active = 0
    expiring = 0
    expired = 0

    for subscription in subscriptions:

        status, days_left = get_status(
            subscription["expiry_date"]
        )

        if status == "Active":
            active += 1

        elif status == "Expiring Soon":
            expiring += 1

        elif status == "Expired":
            expired += 1

        subscription_list.append({
            "id": subscription["id"],
            "name": subscription["name"],
            "category": subscription["category"],
            "start_date": subscription["start_date"],
            "expiry_date": subscription["expiry_date"],
            "amount": subscription["amount"],
            "frequency": subscription["frequency"],
            "notes": subscription["notes"],
            "status": status,
            "days_left": days_left
        })

    total = len(subscription_list)

    return render_template(
        "index.html",
        subscriptions=subscription_list,
        total=total,
        active=active,
        expiring=expiring,
        expired=expired
    )


# --------------------------------------------------
# ADD SUBSCRIPTION
# --------------------------------------------------

@app.route("/add", methods=["POST"])
def add_subscription():

    name = request.form["name"]
    category = request.form["category"]
    start_date = request.form["start_date"]
    expiry_date = request.form["expiry_date"]
    amount = request.form["amount"]
    frequency = request.form["frequency"]
    notes = request.form.get("notes", "")

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO subscriptions
        (
            name,
            category,
            start_date,
            expiry_date,
            amount,
            frequency,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        category,
        start_date,
        expiry_date,
        amount,
        frequency,
        notes
    ))

    conn.commit()
    conn.close()

    return redirect("/")


# --------------------------------------------------
# DELETE SUBSCRIPTION
# --------------------------------------------------

@app.route("/delete/<int:id>")
def delete_subscription(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM subscriptions WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    init_db()

    app.run(debug=True)

