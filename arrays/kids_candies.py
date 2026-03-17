# There are n kids with candies. You are given an integer array candies, where each candies[i] represents the number of candies the ith kid has, and an integer extraCandies, denoting the number of extra candies that you have.

#Return a boolean array result of length n, where result[i] is true if, after giving the ith kid all the extraCandies, they will have the greatest number of candies among all the kids, or false otherwise.

#Note that multiple kids can have the greatest number of candies
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        ans=[]
        
        for i in range(len(candies)):
            c=1
            t=candies[i]
            t+=extraCandies
            for j in range(len(candies)):
                if(t<candies[j]):
                    c=0
                    continue
            if(c==1):
                ans.append(True)
            if(c==0):
                ans.append(False)
           
        return ans
