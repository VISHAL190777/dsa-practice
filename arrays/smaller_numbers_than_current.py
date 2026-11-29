# LeetCode: How Many Numbers Are Smaller Than the Current Number
# Brute-force approach
# Time: O(n^2), Space: O(n)


class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        answer = []

        for i in range(len(nums)):
            count = 0

            for j in range(len(nums)):
                if nums[j] < nums[i]:
                    count += 1

            answer.append(count)

        return answer
