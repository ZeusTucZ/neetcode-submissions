class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        prev2 = 1
        prev1 = 2
        count = prev1
        for i in range(3, n + 1):
            count += prev2
            prev2 = prev1
            prev1 = count

        return count
