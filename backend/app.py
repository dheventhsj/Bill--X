from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "../data/data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"dishes": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/add_dish", methods=["POST"])
def add_dish():
    data = load_data()
    new_dish = request.json
    data["dishes"].append(new_dish)
    save_data(data)
    return jsonify({"message": "Dish added successfully"})

@app.route("/get_dishes", methods=["GET"])
def get_dishes():
    return jsonify(load_data())

@app.route("/summary", methods=["GET"])
def summary():
    data = load_data()
    total_items = sum(d["quantity"] for d in data["dishes"])
    total_revenue = sum(d["quantity"] * d["price"] for d in data["dishes"])
    return jsonify({
        "total_items_sold": total_items,
        "total_revenue": total_revenue
    })

if __name__ == "__main__":
    app.run(debug=True)
