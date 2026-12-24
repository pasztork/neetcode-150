class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars, l, res = set(), 0, 0
        for r in range(len(s)):
            while s[r] in chars:
                chars.remove(s[l])
                l += 1
            chars.add(s[r])
            res = max(res, r - l + 1)
        return res


s = Solution()
assert s.lengthOfLongestSubstring('zxyzxyz') == 3
assert s.lengthOfLongestSubstring('xxxx') == 1
assert s.lengthOfLongestSubstring('') == 0
assert s.lengthOfLongestSubstring('pwwkew') == 3
