%Given the array nums, for each nums[i] find out how many numbers in the array are smaller than it. That is, for each nums[i] you have to count the number of valid j's such that j != i and nums[j] < nums[i].

%Return the answer in an array.

class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        ans=[]
        for i in range(len(nums)):
            c=0
            for j in range(len(nums)):
                if(nums[i]>nums[j]):
                    c+=1
            ans.append(c)

        return ans
