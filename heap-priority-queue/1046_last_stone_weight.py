class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        from heapq import heapify, heappop, heappush
        stones = [-s for s in stones]
        heapify(stones)
        while len(stones) > 1:
            n1 = -heappop(stones)
            n2 = -heappop(stones)
            if n1 > n2:
                heappush(stones, -(n1 - n2))
        return 0 if len(stones) == 0 else -stones[0]

    
s = Solution()
assert s.lastStoneWeight([2, 3, 6, 2, 4]) == 1
assert s.lastStoneWeight([1, 2]) == 1
