class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        arr = [1, 2] + [0] * (n - 2)
        for i in range(2, n):
            arr[i] = arr[i - 2] + arr[i - 1]
        return arr[-1]


s = Solution()
assert s.climbStairs(2) == 2
assert s.climbStairs(3) == 3
