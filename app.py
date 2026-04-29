from flask import Flask, request, jsonify
from db import init_db
from services import add_client, get_clients

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    return {"message": "ACEest Fitness API Running"}

@app.route("/client", methods=["POST"])
def create_client():
    data = request.json

    if not data:
        return {"error": "Invalid input"}, 400

    add_client(data)
    return {"message": "Client added successfully"}

@app.route("/clients", methods=["GET"])
def fetch_clients():
    clients = get_clients()

    return jsonify([
        {
            "id": c[0],
            "name": c[1],
            "age": c[2],
            "weight": c[3],
            "goal": c[4]
        }
        for c in clients
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)