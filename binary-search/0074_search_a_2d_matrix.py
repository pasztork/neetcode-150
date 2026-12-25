from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        low, high = 0, m * n - 1
        while low <= high:
            mid = low + (high - low) // 2
            val = matrix[mid // n][mid % n]
            if val == target: return True
            elif target < val: high = mid - 1
            else: low = mid + 1
        return False


s = Solution()
assert s.searchMatrix([[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 10)
assert not s.searchMatrix(
    [[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 15)
