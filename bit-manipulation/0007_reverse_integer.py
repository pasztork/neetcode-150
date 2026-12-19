class Solution:
    def reverse(self, x: int) -> int:
        import math
        MIN, MAX = -2**31, 2**31 - 1
        res = 0
        while x:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)
            if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
                return 0
            if res < int(MIN  / 10) or (res == int(MIN / 10) and digit < int(math.fmod(MIN, 10))):
                return 0
            res = res * 10 + digit
        return res


s = Solution()
assert s.reverse(1234) == 4321
assert s.reverse(-1234) == -4321
assert s.reverse(1234236467) == 0
