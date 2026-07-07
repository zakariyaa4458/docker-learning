from flask import Flask
import redis

app = Flask(__name__)

r = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

@app.route("/")
def hello_world():
    return "Hello, World! Welcome to the Flask app."

@app.route("/count")
def count():
    count = r.incr("counter")
    return f"Visit count: {count}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002) 