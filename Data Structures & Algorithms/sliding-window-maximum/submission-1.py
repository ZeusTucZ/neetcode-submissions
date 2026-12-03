class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        maxValue = float('-inf')
        indexes = set()
        for i in range(k):
            if nums[i] > maxValue:
                maxValue = nums[i]
                indexes = {i}
            elif nums[i] == maxValue:
                indexes.add(i)

        l, r = 0, k - 1
        res = [maxValue]
        while r < len(nums) - 1:
            r += 1
            if nums[r] > maxValue:
                maxValue = nums[r]
                indexes = {r}
            
            if l in indexes:
                indexes.remove(l)

            l += 1
            if not indexes:
                maxValue = float("-inf")
                for i in range(l, r + 1):
                    if nums[i] > maxValue:
                        maxValue = nums[i]
                        indexes = {i}
                    elif nums[i] == maxValue:
                        indexes.add(i)

            res.append(maxValue)

        return res
