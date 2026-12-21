class Solution:
    def cycle(self, num: int) -> int:
        s = 0
        while num > 0:
            s += (num % 10)**2
            num //= 10
        return s

    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            seen.add(n)
            n = self.cycle(n)
            if n in seen:
                return False
        return True


s = Solution()
assert s.isHappy(100)
assert not s.isHappy(101)
