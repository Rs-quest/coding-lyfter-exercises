import unittest

from logic import FinancialManager, Category, Wallet


class TestFinancialManager(unittest.TestCase):

    def setUp(self):
        self.manager = FinancialManager()

        self.food = Category(1, "Food", "expense", "red")
        self.salary = Category(2, "Salary", "income", "green")

        self.bank = Wallet(1, "Bank", "USD", 500)

        self.manager.add_category(self.food)
        self.manager.add_category(self.salary)
        self.manager.add_wallet(self.bank)

    def test_reject_expense_with_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.manager.register_expense(
                title="Expensive Purchase",
                amount=600,
                date="2026-12-29",
                category=self.food,
                wallet=self.bank
            )
    def test_reject_expense_with_income_category(self):
        with self.assertRaises(ValueError):
            self.manager.register_expense(
                title="Groceries",
                amount=100,
                date="2026-12-29",
                category=self.salary,
                wallet=self.bank
            )

    def test_reject_wallet_not_belonging_to_manager(self):
        other_wallet = Wallet(2, "Cash", "USD", 100)

        with self.assertRaises(ValueError):
            self.manager.register_income(
                title="Freelance",
                amount=200,
                date="2026-12-29",
                category=self.salary,
                wallet=other_wallet
            )

    def test_calculate_balance_after_multiple_transactions(self):
        self.manager.register_income(
            title="Monthly Salary",
            amount=1000,
            date="2026-12-29",
            category=self.salary,
            wallet=self.bank
        )

        self.manager.register_expense(
            title="Groceries",
            amount=200,
            date="2026-12-29",
            category=self.food,
            wallet=self.bank
        )

        self.manager.register_expense(
            title="Transport",
            amount=50,
            date="2026-12-29",
            category=self.food,
            wallet=self.bank
        )

        self.assertEqual(self.bank.calculate_balance(), 1250)

    def test_reject_income_with_zero_amount(self):
        with self.assertRaises(ValueError):
            self.manager.register_income(
                title="Invalid Income",
                amount=0,
                date="2026-12-29",
                category=self.salary,
                wallet=self.bank
            )

    def test_reject_income_with_negative_amount(self):
        with self.assertRaises(ValueError):
            self.manager.register_income(
                title="Invalid Income",
                amount=-100,
                date="2026-12-29",
                category=self.salary,
                wallet=self.bank
            )

    def test_register_expense(self):
        self.manager.register_expense(
            title="Groceries",
            amount=100,
            date="2026-12-29",
            category=self.food,
            wallet=self.bank
        )

        self.assertEqual(len(self.manager.transactions), 1)
        self.assertEqual(self.manager.transactions[0].title, "Groceries")
        self.assertEqual(self.bank.calculate_balance(), 400)

    def test_register_income(self):
        self.manager.register_income(
            title="Monthly Salary",
            amount=1500,
            date="2026-12-29",
            category=self.salary,
            wallet=self.bank
        )

        self.assertEqual(len(self.manager.transactions), 1)
        self.assertEqual(self.manager.transactions[0].title, "Monthly Salary")
        self.assertEqual(self.bank.calculate_balance(), 2000)