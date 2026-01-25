from flask import Flask, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "transactions.json"


def load_transactions():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_transactions(transactions):
    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)


# A1 — Enregistrer une transaction
@app.route("/transaction", methods=["POST"])
def add_transaction():
    data = request.json
    transaction = {
        "P1": data["P1"],
        "P2": data["P2"],
        "t": datetime.now().isoformat(),
        "a": data["a"]
    }

    transactions = load_transactions()
    transactions.append(transaction)
    save_transactions(transactions)

    return jsonify({"message": "Transaction enregistrée"}), 201


# A2 — Toutes les transactions
@app.route("/transactions", methods=["GET"])
def get_transactions():
    return jsonify(load_transactions())


# A3 — Transactions d’une personne
@app.route("/transactions/<name>", methods=["GET"])
def get_transactions_by_person(name):
    transactions = load_transactions()
    result = [
        t for t in transactions if t["P1"] == name or t["P2"] == name
    ]
    return jsonify(result)


# A4 — Solde d’une personne
@app.route("/balance/<name>", methods=["GET"])
def get_balance(name):
    transactions = load_transactions()
    balance = 0

    for t in transactions:
        if t["P2"] == name:
            balance += t["a"]
        if t["P1"] == name:
            balance -= t["a"]

    return jsonify({"person": name, "balance": balance})


if __name__ == "__main__":
    app.run(debug=True)
