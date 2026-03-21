% Given an integer number n, return the difference between the product of its digits and the sum of its digits

class Solution(object):
    def subtractProductAndSum(self, n):
        pro=1
        sum=0
        while n>0:
            rem=n%10
            pro*=rem
            sum+=rem
            n//=10
        return pro-sum
