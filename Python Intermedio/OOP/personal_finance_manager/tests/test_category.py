import unittest

from logic import Category


class TestCategory(unittest.TestCase):

    def setUp(self):
        self.food = Category(1, "Food", "expense", "red")
        self.salary = Category(2, "Salary", "income", "green")

    def test_category_accepts_correct_transaction_type(self):
        self.assertTrue(self.food.can_classify("expense"))
        self.assertTrue(self.salary.can_classify("income"))

    def test_category_rejects_incorrect_transaction_type(self):
        self.assertFalse(self.food.can_classify("income"))
        self.assertFalse(self.salary.can_classify("expense"))

    def test_category_to_dict(self):
        expected = {
            "category_id": 1,
            "name": "Food",
            "allowed_type": "expense",
            "color": "red"
        }

        self.assertEqual(self.food.to_dict(), expected)


if __name__ == "__main__":
    unittest.main()