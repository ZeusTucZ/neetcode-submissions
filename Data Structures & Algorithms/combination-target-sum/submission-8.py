class Solution:
    def combinationSum(self, nums, target):
        res = []

        def bactracking(i, total, subset):
            if total > target:
                return

            if total == target:
                res.append(subset.copy())
                return

            for x in range(i, len(nums)):
                subset.append(nums[x])
                bactracking(x, total + nums[x], subset)

                subset.pop()

        bactracking(0, 0, [])
        return res
