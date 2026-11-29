# LeetCode: Subtract the Product and Sum of Digits of an Integer
# Time: O(d), Space: O(1)


class Solution(object):
    def subtractProductAndSum(self, n):
        product = 1
        digit_sum = 0

        while n > 0:
            digit = n % 10
            product *= digit
            digit_sum += digit
            n //= 10

        return product - digit_sum
