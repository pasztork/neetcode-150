class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for num in nums:
            res = res ^ num
        return res


s = Solution()
assert s.singleNumber([3, 2, 3]) == 2
assert s.singleNumber([7, 6, 6, 7, 8]) == 8
