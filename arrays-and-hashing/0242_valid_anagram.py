class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return len(s) == len(t) and sorted(s) == sorted(t)


if __name__ == '__main__':
    s = Solution()
    assert s.isAnagram('racecar', 'carrace')
    assert not s.isAnagram('jar', 'jam')
    assert s.isAnagram('x', 'x')
