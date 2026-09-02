from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
from datetime import datetime, date

app = Flask(__name__)

DATABASE = "subscriptions.db"


# =========================================================
# DATABASE
# =========================================================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_db()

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


# =========================================================
# CALCULATE STATUS
# =========================================================

def get_status(expiry_date):

    today = date.today()
    expiry = datetime.strptime(expiry_date, "%Y-%m-%d").date()

    days_left = (expiry - today).days

    if days_left < 0:
        return "Expired", days_left

    elif days_left <= 7:
        return "Expiring Soon", days_left

    else:
        return "Active", days_left


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/")
def dashboard():

    conn = get_db()

    subscriptions = conn.execute(
        "SELECT * FROM subscriptions ORDER BY expiry_date ASC"
    ).fetchall()

    conn.close()

    total = len(subscriptions)
    active = 0
    expiring = 0
    expired = 0

    subscription_list = []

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

    return render_template(
        "index.html",
        subscriptions=subscription_list,
        total=total,
        active=active,
        expiring=expiring,
        expired=expired
    )


# =========================================================
# ADD SUBSCRIPTION
# =========================================================

@app.route("/add", methods=["POST"])
def add_subscription():

    name = request.form["name"]
    category = request.form["category"]
    start_date = request.form["start_date"]
    expiry_date = request.form["expiry_date"]
    amount = request.form["amount"]
    frequency = request.form["frequency"]
    notes = request.form.get("notes", "")

    conn = get_db()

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

    return redirect(url_for("dashboard"))


# =========================================================
# DELETE SUBSCRIPTION
# =========================================================

@app.route("/delete/<int:subscription_id>", methods=["POST"])
def delete_subscription(subscription_id):

    conn = get_db()

    conn.execute(
        "DELETE FROM subscriptions WHERE id = ?",
        (subscription_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))


# =========================================================
# NOTIFICATIONS API
# =========================================================

@app.route("/notifications")
def notifications():

    conn = get_db()

    subscriptions = conn.execute(
        "SELECT * FROM subscriptions"
    ).fetchall()

    conn.close()

    notifications_list = []

    for subscription in subscriptions:

        status, days_left = get_status(
            subscription["expiry_date"]
        )

        if status == "Expired":

            notifications_list.append({
                "name": subscription["name"],
                "message": "Subscription has expired.",
                "type": "expired"
            })

        elif status == "Expiring Soon":

            notifications_list.append({
                "name": subscription["name"],
                "message": f"Expires in {days_left} day(s).",
                "type": "warning"
            })

    return jsonify(notifications_list)


# =========================================================
# START APPLICATION
# =========================================================

if __name__ == "__main__":

    init_db()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

