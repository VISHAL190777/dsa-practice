# LeetCode: Find Numbers with Even Number of Digits
# Time: O(total number of digits), Space: O(1)


class Solution(object):
    def findNumbers(self, nums):
        even_digit_count = 0

        for number in nums:
            number = abs(number)
            digit_count = 1 if number == 0 else 0

            while number > 0:
                digit_count += 1
                number //= 10

            if digit_count % 2 == 0:
                even_digit_count += 1

        return even_digit_count
