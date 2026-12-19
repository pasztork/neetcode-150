class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res, acc = [1] * len(nums), 1
        for i, num in enumerate(nums):
            res[i] *= acc
            acc *= num
        acc = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= acc
            acc *= nums[i]
        return res


s = Solution()
assert s.productExceptSelf([1, 2, 4, 6]) == [48, 24, 12, 8]
assert s.productExceptSelf([-1, 0, 1, 2, 3]) == [0, -6, 0, 0, 0]
