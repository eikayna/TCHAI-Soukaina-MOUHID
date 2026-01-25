import json

with open("transactions.json", "r") as f:
    transactions = json.load(f)

# Attaque : suppression de la première transaction
transactions.pop(0)

with open("transactions.json", "w") as f:
    json.dump(transactions, f, indent=4)

print("Transaction supprimée (attaque de double dépense)")
