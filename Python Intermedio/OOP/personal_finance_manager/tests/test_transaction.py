import unittest

from logic import Transaction, Category, Wallet


class TestTransaction(unittest.TestCase):

    def setUp(self):
        self.food = Category(1, "Food", "expense", "red")
        self.bank = Wallet(1, "Bank", "USD", 500)

        self.transaction = Transaction(
            transaction_id=1,
            title="Groceries",
            amount=100,
            date="2026-12-29",
            transaction_type="expense",
            category=self.food,
            source_wallet=self.bank,
            destination_wallet=None
        )

    def test_transaction_attributes(self):
        self.assertEqual(self.transaction.title, "Groceries")
        self.assertEqual(self.transaction.amount, 100)
        self.assertEqual(self.transaction.transaction_type, "expense")
        self.assertEqual(self.transaction.category, self.food)
        self.assertEqual(self.transaction.source_wallet, self.bank)

    def test_transaction_to_dict(self):
        expected = {
            "transaction_id": 1,
            "title": "Groceries",
            "amount": 100,
            "date": "2026-12-29",
            "transaction_type": "expense",
            "category_id": 1,
            "source_wallet_id": 1,
            "destination_wallet_id": None
        }

        self.assertEqual(self.transaction.to_dict(), expected)


if __name__ == "__main__":
    unittest.main()