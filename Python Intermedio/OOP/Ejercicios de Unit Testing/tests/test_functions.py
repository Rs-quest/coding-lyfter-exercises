
import unittest
from contextlib import redirect_stdout
from io import StringIO

from lyfter_ejercicios_funciones import (
    sum_list,
    reverse_string,
    count_case,
    sort_words,
    is_prime,
    filter_primes
)


class TestSumList(unittest.TestCase):

    def test_sum_positive_numbers(self):
        # Arrange
        numbers = [4, 6, 2, 29]

        # Act
        result = sum_list(numbers)

        # Assert
        self.assertEqual(result, 41)

    def test_sum_negative_numbers(self):
        numbers = [-2, -3, 5]
        result = sum_list(numbers)
        self.assertEqual(result, 0)

    def test_sum_empty_list(self):
        numbers = []
        result = sum_list(numbers)
        self.assertEqual(result, 0)


class TestReverseString(unittest.TestCase):

    def test_reverse_sentence(self):
        text = "Hola mundo"
        result = reverse_string(text)
        self.assertEqual(result, "odnum aloH")

    def test_reverse_word(self):
        text = "Python"
        result = reverse_string(text)
        self.assertEqual(result, "nohtyP")

    def test_reverse_empty_string(self):
        text = ""
        result = reverse_string(text)
        self.assertEqual(result, "")


class TestCountCase(unittest.TestCase):

    def test_count_mixed_case(self):
        text = "I love Nación Sushi"
        output = StringIO()

        with redirect_stdout(output):
            count_case(text)

        self.assertEqual(
            output.getvalue().strip(),
            "There's 3 upper cases and 13 lower cases"
        )

    def test_count_only_uppercase(self):
        text = "HELLO"
        output = StringIO()

        with redirect_stdout(output):
            count_case(text)

        self.assertEqual(
            output.getvalue().strip(),
            "There's 5 upper cases and 0 lower cases"
        )

    def test_count_only_lowercase(self):
        text = "hello"
        output = StringIO()

        with redirect_stdout(output):
            count_case(text)

        self.assertEqual(
            output.getvalue().strip(),
            "There's 0 upper cases and 5 lower cases"
        )


class TestSortWords(unittest.TestCase):

    def test_sort_words_random_order(self):
        text = "python-variable-funcion-computadora-monitor"
        result = sort_words(text)
        self.assertEqual(
            result,
            "computadora-funcion-monitor-python-variable"
        )

    def test_sort_words_already_sorted(self):
        text = "apple-banana-orange"
        result = sort_words(text)
        self.assertEqual(result, "apple-banana-orange")

    def test_sort_words_repeated_words(self):
        text = "banana-apple-banana"
        result = sort_words(text)
        self.assertEqual(result, "apple-banana-banana")


class TestIsPrime(unittest.TestCase):

    def test_prime_number(self):
        self.assertTrue(is_prime(7))

    def test_small_prime_number(self):
        self.assertTrue(is_prime(2))

    def test_another_prime_number(self):
        self.assertTrue(is_prime(13))


class TestFilterPrimes(unittest.TestCase):

    def test_filter_primes_from_mixed_list(self):
        numbers = [1, 4, 6, 7, 13, 9, 67]
        result = filter_primes(numbers)
        self.assertEqual(result, [7, 13, 67])

    def test_filter_primes_without_primes(self):
        numbers = [1, 4, 6, 8, 9]
        result = filter_primes(numbers)
        self.assertEqual(result, [])

    def test_filter_primes_all_primes(self):
        numbers = [2, 3, 5, 7]
        result = filter_primes(numbers)
        self.assertEqual(result, [2, 3, 5, 7])


if __name__ == "__main__":
    unittest.main()
