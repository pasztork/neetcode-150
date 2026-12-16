class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = dict()  # value to index
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i
        assert False


s = Solution()
nums = [3, 4, 5, 6]
target = 7
assert s.twoSum(nums, target) == [0, 1]
nums = [4, 5, 6]
target = 10
assert s.twoSum(nums, target) == [0, 2]
nums = [5, 5]
target = 10
assert s.twoSum(nums, target) == [0,1]
