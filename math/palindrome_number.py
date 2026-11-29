# LeetCode: Palindrome Number
# Reverse the digits and compare with the original number.
# Time: O(d), Space: O(1)


class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False

        original = x
        reversed_number = 0

        while x > 0:
            digit = x % 10
            reversed_number = reversed_number * 10 + digit
            x //= 10

        return reversed_number == original
