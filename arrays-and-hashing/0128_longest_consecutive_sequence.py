class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest = 0
        nums = set(nums)
        for num in nums:
            if num - 1 not in nums:
                cnt, nxt = 1, num + 1
                while nxt in nums:
                    cnt, nxt = cnt + 1, nxt + 1
                longest = max(longest, cnt)
        return longest


s = Solution()
assert s.longestConsecutive([2, 20, 4, 10, 3, 4, 5]) == 4
assert s.longestConsecutive([0, 3, 2, 5, 4, 6, 1, 1]) == 7
