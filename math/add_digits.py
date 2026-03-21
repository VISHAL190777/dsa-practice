% Given an integer num, repeatedly add all its digits until the result has only one digit, and return it

class Solution(object):
    def addDigits(self, num):
        while num>=10:
            s=0
            while num>0:
                rem=num%10
                s+=rem
                num//=10
            num=s
        return num
