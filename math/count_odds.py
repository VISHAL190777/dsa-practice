# LeetCode: Count Odd Numbers in an Interval Range
# Time: O(1), Space: O(1)


class Solution(object):
    def countOdds(self, low, high):
        return (high + 1) // 2 - low // 2
