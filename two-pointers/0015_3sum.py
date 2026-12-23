from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums) - 2):
            if nums[i] > 0:  # no more solutions
                break

            if i > 0 and nums[i] == nums[i - 1]:  # filter duplicates
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = nums[i] + nums[l] + nums[r]
                if three_sum < 0:
                    l += 1
                elif three_sum > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return res


def check(a: List[List[int]], b: List[List[int]]) -> bool:
    if len(a) != len(b):
        return False

    for la, lb in zip(a, b):
        la.sort()
        lb.sort()
    a = [tuple(la) for la in a]
    b = [tuple(lb) for lb in b]
    for ea, eb in zip(a, b):
        if ea != eb:
            return False
    return True


s = Solution()
assert check(s.threeSum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
assert check(s.threeSum([0, 1, 1]), [])
assert check(s.threeSum([0, 0, 0]), [[0, 0, 0]])
