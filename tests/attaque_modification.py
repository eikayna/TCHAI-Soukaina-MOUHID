import json

with open("transactions.json", "r") as f:
    transactions = json.load(f)

transactions[0]["a"] = 5000  # attaque

with open("transactions.json", "w") as f:
    json.dump(transactions, f, indent=4)

print("Montant de la transaction modifié")
