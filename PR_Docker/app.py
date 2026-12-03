from flask import Flask
import redis, os

app = Flask(__name__)
r = redis.Redis(host=os.environ.get("REDIS_HOST", "db"), port=6379)

@app.route("/")
def index():
    count = r.incr("visits")
    return f"<h1>My Docker App</h1><p>Duchenko Veronika Andriivna</p><p>Відвідувань: {count}</p>"

app.run(host="0.0.0.0", port=5000)
