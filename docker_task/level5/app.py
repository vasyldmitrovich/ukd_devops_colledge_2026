import os
import time

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)


def connect_db():
    for attempt in range(10):
        try:
            return psycopg2.connect(
                host=os.getenv("DB_HOST", "db"),
                database=os.getenv("DB_NAME", "docker_db"),
                user=os.getenv("DB_USER", "docker_user"),
                password=os.getenv("DB_PASSWORD", "docker_pass")
            )
        except psycopg2.OperationalError:
            print("Waiting for PostgreSQL...")
            time.sleep(3)

    raise Exception("Could not connect to PostgreSQL")


@app.route("/")
def home():
    connection = connect_db()

    try:
        cursor = connection.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")
        cursor.execute("INSERT INTO visits DEFAULT VALUES RETURNING id")
        visit_id = cursor.fetchone()[0]
        connection.commit()
        cursor.close()

        return jsonify({
            "message": "My Docker App is working!",
            "database": "PostgreSQL connected",
            "visit_id": visit_id
        })
    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
