# LeetCode: Kids With the Greatest Number of Candies
# Time: O(n), Space: O(n)


class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        greatest = max(candies)
        answer = []

        for candy_count in candies:
            if candy_count + extraCandies >= greatest:
                answer.append(True)
            else:
                answer.append(False)

        return answer
