import unittest

from logic import Wallet


class TestWallet(unittest.TestCase):

    def setUp(self):
        self.bank = Wallet(1, "Bank", "USD", 500)

    def test_wallet_attributes(self):
        self.assertEqual(self.bank.wallet_id, 1)
        self.assertEqual(self.bank.name, "Bank")
        self.assertEqual(self.bank.currency, "USD")
        self.assertEqual(self.bank.initial_balance, 500)

    def test_wallet_starts_with_empty_transactions(self):
        self.assertEqual(self.bank.get_transactions(), [])

    def test_wallet_initial_balance(self):
        self.assertEqual(self.bank.calculate_balance(), 500)


if __name__ == "__main__":
    unittest.main()