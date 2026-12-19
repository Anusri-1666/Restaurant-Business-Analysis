
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3
from pathlib import Path

app = Flask(__name__)
CORS(app)

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE = BASE_DIR / "database" / "restaurant_deploy.db"
FRONTEND_DIR = BASE_DIR / "frontend"
VISUALIZATIONS_DIR = BASE_DIR / "visualizations"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Display the frontend dashboard
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


# Load CSS
@app.route("/style.css")
def style():
    return send_from_directory(FRONTEND_DIR, "style.css")


# Load JavaScript
@app.route("/script.js")
def script():
    return send_from_directory(FRONTEND_DIR, "script.js")


# Display visualization images
@app.route("/visualizations/<path:filename>")
def visualizations(filename):
    return send_from_directory(VISUALIZATIONS_DIR, filename)


# API: Project summary
@app.route("/api/summary")
def summary():
    connection = get_db_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM restaurants"
    ).fetchone()[0]

    average_rating = connection.execute(
        "SELECT ROUND(AVG(rate), 2) FROM restaurants"
    ).fetchone()[0]

    average_cost = connection.execute(
        'SELECT ROUND(AVG("approx_cost(for two people)"), 2) FROM restaurants'
    ).fetchone()[0]

    connection.close()

    return jsonify({
        "total_restaurants": total,
        "average_rating": average_rating,
        "average_cost": average_cost
    })


# API: Top 10 locations
@app.route("/api/locations")
def locations():
    connection = get_db_connection()

    rows = connection.execute("""
        SELECT location, COUNT(*) AS total_restaurants
        FROM restaurants
        GROUP BY location
        ORDER BY total_restaurants DESC
        LIMIT 10
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])


# API: Customer sentiment
@app.route("/api/sentiment")
def sentiment():
    connection = get_db_connection()

    rows = connection.execute("""
        SELECT sentiment, total_reviews, percentage
        FROM sentiment_summary
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])


# API: Restaurant search
@app.route("/api/restaurants")
def restaurants():
    search = request.args.get("search", "")

    connection = get_db_connection()

    rows = connection.execute("""
        SELECT name, location, cuisines, rate, votes,
               "approx_cost(for two people)" AS average_cost,
               online_order
        FROM restaurants
        WHERE name LIKE ?
        LIMIT 100
    """, (f"%{search}%",)).fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
