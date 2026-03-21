%Given an integer num, return the number of digits in num that divide num.

%An integer val divides nums if nums % val == 0

  class Solution(object):
    def countDigits(self, num):
        c=0
        t=num
        while num>0:
            rem=num%10
            if(t%rem==0):
                c+=1
            num//=10
        return c
