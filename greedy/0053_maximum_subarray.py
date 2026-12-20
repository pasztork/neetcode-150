class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        dp = [nums[0]] + [0] * (len(nums)-1)
        for i in range(1, len(nums)):
            dp[i] = dp[i-1] + nums[i] if dp[i-1] + nums[i] > nums[i] else nums[i]
        return max(dp)


s = Solution()
assert s.maxSubArray([2, -3, 4, -2, 2, 1, -1, 4]) == 8
assert s.maxSubArray([-1]) == -1
