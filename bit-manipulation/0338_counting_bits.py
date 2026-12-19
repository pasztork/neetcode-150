class Solution:
    def countBits(self, n: int) -> list[int]:
        res = [0] * (n + 1)
        for i in range(1, n + 1):
            res[i] = res[i >> 1] + (i & 1)
        return res


s = Solution()
assert s.countBits(4) == [0, 1, 1, 2, 1]
