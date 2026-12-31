class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res, counts, l, maxf = 0, {}, 0, 0
        for r in range(len(s)):
            counts[s[r]] = counts.get(s[r], 0) + 1
            maxf = max(maxf, counts[s[r]])
            if (r - l + 1) - maxf > k:
                counts[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res


s = Solution()
assert s.characterReplacement('XYYX', 2) == 4
assert s.characterReplacement('AAABABB', 1) == 5
