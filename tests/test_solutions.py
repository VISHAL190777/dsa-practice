import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_solution(relative_path, module_name):
    file_path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution


KidsCandies = load_solution("arrays/kids_candies.py", "kids_candies")
SmallerNumbers = load_solution("arrays/smaller_numbers_than_current.py", "smaller_numbers")
TwoSum = load_solution("arrays/two_sum.py", "two_sum")
FizzBuzz = load_solution("basic_logic/fizz_buzz.py", "fizz_buzz")
AddDigits = load_solution("math/add_digits.py", "add_digits")
CountDigits = load_solution("math/count_digits_divide.py", "count_digits")
CountOdds = load_solution("math/count_odds.py", "count_odds")
EvenDigitCount = load_solution("math/even_digit_count.py", "even_digit_count")
Palindrome = load_solution("math/palindrome_number.py", "palindrome_number")
SubtractProductSum = load_solution("math/subtract_product_sum.py", "subtract_product_sum")
AddStrings = load_solution("string/add_string.py", "add_strings")


class TestSolutions(unittest.TestCase):
    def test_kids_with_candies(self):
        self.assertEqual(KidsCandies().kidsWithCandies([2, 3, 5, 1, 3], 3),
                         [True, True, True, False, True])

    def test_smaller_numbers(self):
        self.assertEqual(SmallerNumbers().smallerNumbersThanCurrent([8, 1, 2, 2, 3]),
                         [4, 0, 1, 1, 3])

    def test_two_sum(self):
        self.assertEqual(TwoSum().twoSum([2, 7, 11, 15], 9), [0, 1])

    def test_fizz_buzz(self):
        self.assertEqual(FizzBuzz().fizzBuzz(5),
                         ["1", "2", "Fizz", "4", "Buzz"])

    def test_add_digits(self):
        self.assertEqual(AddDigits().addDigits(38), 2)
        self.assertEqual(AddDigits().addDigits(0), 0)

    def test_count_digits_that_divide(self):
        self.assertEqual(CountDigits().countDigits(1248), 4)
        self.assertEqual(CountDigits().countDigits(1012), 3)

    def test_count_odds(self):
        self.assertEqual(CountOdds().countOdds(3, 7), 3)
        self.assertEqual(CountOdds().countOdds(8, 10), 1)

    def test_even_digit_count(self):
        self.assertEqual(EvenDigitCount().findNumbers([12, 345, 2, 6, 7896]), 2)
        self.assertEqual(EvenDigitCount().findNumbers([0]), 0)

    def test_palindrome(self):
        self.assertTrue(Palindrome().isPalindrome(121))
        self.assertFalse(Palindrome().isPalindrome(-121))
        self.assertFalse(Palindrome().isPalindrome(10))

    def test_subtract_product_and_sum(self):
        self.assertEqual(SubtractProductSum().subtractProductAndSum(234), 15)

    def test_add_strings(self):
        solver = AddStrings()
        self.assertEqual(solver.addStrings("11", "123"), "134")
        self.assertEqual(solver.addStrings("999", "1"), "1000")
        self.assertEqual(solver.addStrings("0", "0"), "0")


if __name__ == "__main__":
    unittest.main()
