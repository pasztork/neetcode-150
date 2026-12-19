class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        for s in range(2 ** len(nums)):
            i, lst = len(nums) - 1, []
            while s > 0:
                if s & 0b1 > 0:
                    lst.append(nums[i])
                s = s >> 1
                i -= 1
            ans.append(lst)
        return ans


s = Solution()
print(s.subsets([1, 2, 3]))
print(s.subsets([7]))
