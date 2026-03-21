% Given an array nums of integers, return how many of them contain an even number of digits

class Solution(object):
    def findNumbers(self, nums):
        s=0
        for i in range(len(nums)):
            c=0
            t=nums[i]
            while t>0:
                rem=t%10
                c+=1
                t//=10
            if(c%2==0):
                s+=1
        return s 
