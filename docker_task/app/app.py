from flask import Flask
import redis

app = Flask(__name__)
db = redis.Redis(host="db", port=6379)

@app.route("/")
def home():
    count = db.incr("visits")
    return f"<h1>Docker App - Natalia Lavro</h1><p>Visits: {count}</p>"

app.run(host="0.0.0.0", port=5000)
