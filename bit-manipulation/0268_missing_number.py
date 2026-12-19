class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        return (len(nums) + 1) * len(nums) // 2 - sum(nums)


s = Solution()
assert s.missingNumber([1, 2, 3]) == 0
assert s.missingNumber([0, 2]) == 1
