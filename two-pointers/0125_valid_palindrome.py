class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l <= r:
            while l < len(s) and not s[l].isalnum(): l += 1
            while r >= 0 and not s[r].isalnum(): r -= 1
            if r < 0 or l >= len(s): return True
            if s[l].lower() != s[r].lower(): return False
            l += 1
            r -= 1
        return True


s = Solution()
assert s.isPalindrome('Was it a car or a cat I saw?')
assert not s.isPalindrome('tab a cat')
assert s.isPalindrome(' ')
