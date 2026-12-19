class Solution:
    def reverseBits(self, n: int) -> int:
        res, cnt = 0, 0
        while n:
            res = (res << 1) + (n & 1)
            n >>= 1
            cnt += 1
        return res << (32 - cnt)


s = Solution()
assert s.reverseBits(21) == 2818572288
