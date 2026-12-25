import math
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while low <= high:
            mid = low + (high - low) // 2
            if sum(math.ceil(p / mid) for p in piles) <= h: high = mid - 1
            else: low = mid + 1
        return low


s = Solution()
assert s.minEatingSpeed([1, 4, 3, 2], 9) == 2
assert s.minEatingSpeed([25, 10, 23, 4], 4) == 25
assert s.minEatingSpeed([1000000000, 1, 1], 5) == 333333334
