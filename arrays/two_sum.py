# LeetCode: Two Sum
# Brute-force approach
# Time: O(n^2), Auxiliary space: O(1)


class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                current_sum = nums[i] + nums[j]

                if current_sum == target:
                    return [i, j]

        return []
