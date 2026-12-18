class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, mid, r = 0, (len(nums) - 1) // 2, len(nums) - 1
        while l <= r:
            if nums[mid] == target: return mid
            elif nums[mid] > target: r = mid - 1
            else: l = mid + 1
            mid = l + (r - l) // 2  # (l + r) // 2 can overflow
        return -1


s = Solution()
assert s.search([-1, 0, 2, 4, 6, 8], 4) == 3
assert s.search([-1, 0, 2, 4, 6, 8], 3) == -1
