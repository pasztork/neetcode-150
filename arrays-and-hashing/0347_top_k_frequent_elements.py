class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter
        return [v for v, _ in sorted(Counter(nums).items(), key=lambda x: x[1])][-k:]


s = Solution()
assert set(s.topKFrequent([1, 2, 2, 3, 3, 3], 2)) == set([2, 3])
assert set(s.topKFrequent([7, 7], 1)) == set([7])
assert set(s.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == set([1, 2])
