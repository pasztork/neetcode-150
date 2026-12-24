from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)

        stack = []
        left_most = [0] * n
        for i in range(len(heights)):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                left_most[i] = stack[-1] + 1
            stack.append(i)

        stack = []
        right_most = [n - 1] * n
        for i in range(len(heights) - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                right_most[i] = stack[-1] - 1
            stack.append(i)

        return max([(r - l + 1) * h for l, r, h in zip(left_most, right_most, heights)])


s = Solution()
assert s.largestRectangleArea([7, 1, 7, 2, 2, 4]) == 8
assert s.largestRectangleArea([1, 3, 7]) == 7
assert s.largestRectangleArea([1, 2, 3, 4, 5]) == 9
