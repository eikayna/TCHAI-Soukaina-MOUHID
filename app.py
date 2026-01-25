from flask import Flask, request, jsonify
import json
from datetime import datetime
import hashlib

app = Flask(__name__)
DATA_FILE = "transactions.json"


# =============================
# Utilitaires
# =============================
def load_transactions():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_transactions(transactions):
    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)


def compute_hash(P1, P2, t, a, previous_hash):
    data = f"{P1}{P2}{t}{a}{previous_hash}"
    return hashlib.sha256(data.encode()).hexdigest()


# =============================
# A1 — Enregistrer une transaction
# =============================
@app.route("/transaction", methods=["POST"])
def add_transaction():
    data = request.json
    transactions = load_transactions()

    t = datetime.now().isoformat()

    if len(transactions) == 0:
        previous_hash = "GENESIS"
    else:
        previous_hash = transactions[-1]["h"]

    h = compute_hash(
        data["P1"],
        data["P2"],
        t,
        data["a"],
        previous_hash
    )

    transaction = {
        "P1": data["P1"],
        "P2": data["P2"],
        "t": t,
        "a": data["a"],
        "previous_hash": previous_hash,
        "h": h
    }

    transactions.append(transaction)
    save_transactions(transactions)

    return jsonify({"message": "Transaction enregistrée"}), 201


# =============================
# A2 — Toutes les transactions
# =============================
@app.route("/transactions", methods=["GET"])
def get_transactions():
    return jsonify(load_transactions())


# =============================
# A3 — Transactions d’une personne
# =============================
@app.route("/transactions/<name>", methods=["GET"])
def get_transactions_by_person(name):
    transactions = load_transactions()
    result = [
        t for t in transactions if t["P1"] == name or t["P2"] == name
    ]
    return jsonify(result)


# =============================
# A4 — Solde d’une personne
# =============================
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


# =============================
# A5 — Vérification de l’intégrité (chaînée)
# =============================
@app.route("/verify", methods=["GET"])
def verify_integrity():
    transactions = load_transactions()
    invalid = []

    for i, t in enumerate(transactions):
        if i == 0:
            expected_previous_hash = "GENESIS"
        else:
            expected_previous_hash = transactions[i - 1]["h"]

        recalculated_hash = compute_hash(
            t["P1"],
            t["P2"],
            t["t"],
            t["a"],
            expected_previous_hash
        )

        if (
            t["previous_hash"] != expected_previous_hash
            or t["h"] != recalculated_hash
        ):
            invalid.append(i)

    if invalid:
        return jsonify({
            "integrity": False,
            "invalid_transactions": invalid
        })
    else:
        return jsonify({
            "integrity": True,
            "message": "Toutes les transactions sont intègres"
        })


# =============================
# Lancement du serveur
# =============================
if __name__ == "__main__":
    app.run(debug=True)
