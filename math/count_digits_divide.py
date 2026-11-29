# LeetCode: Count the Digits That Divide a Number
# Time: O(d), Space: O(1)


class Solution(object):
    def countDigits(self, num):
        original = num
        count = 0

        while num > 0:
            digit = num % 10

            # A zero digit cannot be used as a divisor.
            if digit != 0 and original % digit == 0:
                count += 1

            num //= 10

        return count
