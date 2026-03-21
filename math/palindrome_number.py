%Given an integer x, return true if x is a palindrome, and false otherwise.

class Solution(object):
    def isPalindrome(self, x):
      rev=0
        t=x
        while t>0:
            rem=t%10
            rev=rev*10+rem
            t//=10
        return  rev==x
