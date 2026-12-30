from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        return nums[l]


s = Solution()
assert s.findMin([3, 4, 5, 6, 1, 2]) == 1
assert s.findMin([4, 5, 0, 1, 2, 3]) == 0
assert s.findMin([4, 5, 6, 7]) == 4
assert s.findMin([1]) == 1
assert s.findMin([2, 1]) == 1
