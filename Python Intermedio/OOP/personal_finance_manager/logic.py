
class Transaction:
    def __init__(self, transaction_id, title, amount, date, transaction_type, category, source_wallet, destination_wallet):
        self.transaction_id = transaction_id
        self.title = title
        self.amount = amount
        self.date = date
        self.transaction_type = transaction_type
        self.category = category
        self.source_wallet = source_wallet
        self.destination_wallet = destination_wallet
    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "title": self.title,
            "amount": self.amount,
            "date": self.date,
            "transaction_type": self.transaction_type,
            "category_id": self.category.category_id,
            "source_wallet_id": self.source_wallet.wallet_id if self.source_wallet else None,
            "destination_wallet_id": self.destination_wallet.wallet_id if self.destination_wallet else None
            }

class Category:
    def __init__(self, category_id, name, allowed_type, color):
        self.category_id = category_id
        self.name = name
        self.allowed_type = allowed_type
        self.color = color

    def can_classify(self, transaction_type):
        return transaction_type == self.allowed_type

    def to_dict(self):
        return {
        "category_id": self.category_id,
        "name": self.name,
        "allowed_type": self.allowed_type,
        "color": self.color
        }



class Wallet:
    def __init__(self, wallet_id, name, currency, initial_balance):
        self.wallet_id = wallet_id
        self.name = name
        self.currency = currency
        self.initial_balance = initial_balance
        self.transactions = []

    def get_transactions(self):
        return self.transactions

    def calculate_balance(self):
        balance = self.initial_balance

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                balance += transaction.amount

            elif transaction.transaction_type == "expense":
                balance -= transaction.amount

        return balance
    def to_dict(self):
        return {
            "wallet_id": self.wallet_id,
            "name": self.name,
            "currency": self.currency,
            "initial_balance": self.initial_balance
            }


class FinancialManager:
    def __init__(self):
        self.transactions = []
        self.wallets = []
        self.categories = []

    def add_wallet(self, wallet):
        self.wallets.append(wallet)
    def add_category(self, category):
        self.categories.append(category)
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
    def register_expense(self, title, amount, date, category, wallet):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if wallet not in self.wallets:
            raise ValueError("Wallet does not belong to this financial manager")
        if category not in self.categories:
            raise ValueError("Category does not belong to this financial manager")
        if not category.can_classify("expense"):
            raise ValueError("Category is not valid for expenses")
        if wallet.calculate_balance() < amount:
            raise ValueError("Insufficient funds")
        transaction = Transaction(
            transaction_id=len(self.transactions) + 1,
            title=title,
            amount=amount,
            date=date,
            transaction_type="expense",
            category=category,
            source_wallet=wallet,
            destination_wallet=None
        )
        self.transactions.append(transaction)
        wallet.transactions.append(transaction)
        
    def get_categories_data(self):
        categories_data = []
        for category in self.categories:
            categories_data.append(category.to_dict())
        return categories_data
        
        new_transaction = Transaction(
            transaction_id=len(self.transactions) + 1,
            title=title,
            amount=amount,
            date=date,
            transaction_type="expense",
            category=category,
            source_wallet=wallet,
            destination_wallet=None
            )
        self.transactions.append(new_transaction)
        wallet.transactions.append(new_transaction)
    def register_income(self,title,amount,date,category,wallet):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if not category.can_classify("income"):
            raise ValueError("Category is not valid for income")
        if wallet not in self.wallets:
            raise ValueError("Wallet does not belong to this financial manager")
        if category not in self.categories:
            raise ValueError("Category does not belong to this financial manager")
        

        
        new_transaction = Transaction(
            transaction_id=len(self.transactions) + 1,
            title=title,
            amount=amount,
            date=date,
            transaction_type="income",
            category=category,
            source_wallet=None,
            destination_wallet=wallet
            )
        self.transactions.append(new_transaction)
        wallet.transactions.append(new_transaction)
    def get_categories_by_type(self, transaction_type):
        matching_categories = []
        for category in self.categories:
            if category.can_classify(transaction_type):
                matching_categories.append(category)
        return matching_categories
    def restore_categories(self, categories_data):
        for category_data in categories_data:
            category = Category(
                category_id=category_data["category_id"],
                name=category_data["name"],
                allowed_type=category_data["allowed_type"],
                color=category_data["color"]
                )
            self.add_category(category)
    def get_transactions_data(self):
        transactions_data = []
        for transaction in self.transactions:
            transactions_data.append(transaction.to_dict())
        return transactions_data

    def get_wallets_data(self):
        wallets_data = []
        for wallet in self.wallets:
            wallets_data.append(wallet.to_dict())
        return wallets_data

    def restore_wallets(self, wallets_data):
        for wallet_data in wallets_data:
            wallet = Wallet(
                wallet_id=wallet_data["wallet_id"],
                name=wallet_data["name"],
                currency=wallet_data["currency"],
                initial_balance=wallet_data["initial_balance"]
            )
            self.add_wallet(wallet)
    def get_category_by_id(self, category_id):
        for category in self.categories:
            if category.category_id == category_id:
                return category
        return None
    def get_wallet_by_id(self, wallet_id):
        for wallet in self.wallets:
            if wallet.wallet_id == wallet_id:
                return wallet
            return None
    def restore_transactions(self, transactions_data):
        for transaction_data in transactions_data:
            category = self.get_category_by_id(
                transaction_data["category_id"]
            )
            source_wallet_id = transaction_data["source_wallet_id"]
            destination_wallet_id = transaction_data["destination_wallet_id"]
            
            source_wallet = (
                self.get_wallet_by_id(source_wallet_id)
                if source_wallet_id is not None else None
            )
            destination_wallet = (
                self.get_wallet_by_id(destination_wallet_id)
                if destination_wallet_id is not None else None
            )
            transaction = Transaction(
                transaction_id=transaction_data["transaction_id"],
                title=transaction_data["title"],
                amount=transaction_data["amount"],
                date=transaction_data["date"],
                transaction_type=transaction_data["transaction_type"],
                category=category,
                source_wallet=source_wallet,
                destination_wallet=destination_wallet
            )
            
            self.transactions.append(transaction)
            
            if source_wallet is not None:
                source_wallet.transactions.append(transaction)
            if destination_wallet is not None:
                destination_wallet.transactions.append(transaction)


# TESTING


if __name__ == "__main__":

    # Create financial manager
    finance_manager = FinancialManager()

    # Create wallet
    bank = Wallet(
        wallet_id=1,
        name="Bank",
        currency="USD",
        initial_balance=500
    )

    # Create categories
    food_category = Category(
        category_id=1,
        name="Food",
        allowed_type="expense",
        color="red"
    )

    salary_category = Category(
        category_id=2,
        name="Salary",
        allowed_type="income",
        color="green"
    )

    # Add objects to financial manager
    finance_manager.add_wallet(bank)
    finance_manager.add_category(food_category)
    finance_manager.add_category(salary_category)

    # Register expense
    finance_manager.register_expense(
        title="Supermarket",
        amount=80,
        date="2026-12-28",
        category=food_category,
        wallet=bank
    )

    # Register income
    finance_manager.register_income(
        title="Monthly Salary",
        amount=1500,
        date="2026-12-29",
        category=salary_category,
        wallet=bank
    )

    # Display results
    print("Wallet balance:", bank.calculate_balance())
    print("Total transactions:", len(finance_manager.transactions))
    print("Wallet transactions:", len(bank.transactions))
    print("Expense categories:",
          [category.name for category in finance_manager.get_categories_by_type("expense")])
    print("Income categories:",
          [category.name for category in finance_manager.get_categories_by_type("income")])