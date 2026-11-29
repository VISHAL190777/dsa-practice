# LeetCode: Add Digits
# Repeatedly add the digits until one digit remains.
# Time: O(d^2) in the simple repeated-sum approach, Space: O(1)


class Solution(object):
    def addDigits(self, num):
        num = abs(num)

        while num >= 10:
            digit_sum = 0

            while num > 0:
                digit = num % 10
                digit_sum += digit
                num //= 10

            num = digit_sum

        return num
