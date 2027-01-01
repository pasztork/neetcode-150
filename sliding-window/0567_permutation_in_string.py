class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1counts, s2counts = {}, {}
        for i in range(len(s1)):
            c1, c2 = s1[i], s2[i]
            s1counts[c1] = s1counts.get(c1, 0) + 1
            s2counts[c2] = s2counts.get(c2, 0) + 1
        if s1counts == s2counts:
            return True
        for start in range(1, len(s2) - len(s1) + 1):
            cp, cn = s2[start - 1], s2[start + len(s1) - 1]
            s2counts[cp] = s2counts[cp] - 1
            s2counts[cn] = s2counts.get(cn, 0) + 1
            if s1counts == {k: v for k, v in s2counts.items() if v > 0}:
                return True
        return False


s = Solution()
assert s.checkInclusion('abc', 'lecabee')
assert not s.checkInclusion('abc', 'lecaabee')
assert s.checkInclusion('adc', 'dcda')
