import json

def save_categories(categories_data):
    with open("data/categories.json", "w", encoding="utf-8") as file:
        json.dump(categories_data, file, indent=4)


def save_transactions(transactions_data):
    with open("data/transactions.json", "w", encoding="utf-8") as file:
        json.dump(transactions_data, file, indent=4)


def load_categories():
    with open("data/categories.json", "r", encoding="utf-8") as file:
        return json.load(file)

def load_transactions():
    with open("data/transactions.json", "r", encoding="utf-8") as file:
        return json.load(file)

def save_wallets(wallets_data):
    with open("data/wallets.json", "w", encoding="utf-8") as file:
        json.dump(wallets_data, file, indent=4)

def load_wallets():
    with open("data/wallets.json", "r", encoding="utf-8") as file:
        return json.load(file)