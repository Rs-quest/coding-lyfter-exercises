import unittest
from bubble_sort import bubble_sort


class TestBubbleSort(unittest.TestCase):

    def test_small_list(self):
        numbers = [18, -11, 68, 6, 32, 53, -2]
        result = bubble_sort(numbers)
        self.assertEqual(result, [-11, -2, 6, 18, 32, 53, 68])

    def test_large_list(self):
        numbers = list(range(150, 0, -1))
        result = bubble_sort(numbers)
        self.assertEqual(result, list(range(1, 151)))

    def test_empty_list(self):
        numbers = []
        result = bubble_sort(numbers)
        self.assertEqual(result, [])

    def test_invalid_parameter(self):
        numbers = "not a list"

        with self.assertRaises(TypeError):
            bubble_sort(numbers)


if __name__ == '__main__':
    unittest.main()