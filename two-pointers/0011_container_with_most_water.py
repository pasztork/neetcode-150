from typing import List


class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area, l, r = float('-inf'), 0, len(heights) - 1
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            max_area = max(area, max_area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_area


s = Solution()
assert s.maxArea([1, 7, 2, 5, 4, 7, 3, 6]) == 36
assert s.maxArea([2, 2, 2]) == 4
assert s.maxArea([1, 7, 2, 5, 12, 3, 500, 500, 7, 8, 4, 7, 3, 6]) == 500
