from flask import Flask, jsonify

app = Flask(__name__)

TASKS = [
    {"id": 1, "title": "Learn Docker", "done": False},
    {"id": 2, "title": "Set up CI/CD", "done": False},
]

@app.route("/")
def home():
    return jsonify({"message": "devops-starter is running"})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/tasks")
def get_tasks():
    return jsonify({"tasks": TASKS})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
