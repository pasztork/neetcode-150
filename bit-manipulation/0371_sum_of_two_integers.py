class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask, max_int = 0xFFFFFFFF, 0x7FFFFFFF
        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask
        return a if a <= max_int else ~(a ^ mask)


s = Solution()
assert s.getSum(1, 1) == 2
assert s.getSum(4, 7) == 11
