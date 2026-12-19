class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            res += n % 2
            n >>= 1
        return res


s = Solution()
assert s.hammingWeight(23) == 4
assert s.hammingWeight(2147483645) == 30
