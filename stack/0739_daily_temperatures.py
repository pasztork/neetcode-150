from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []  # pair: (temp, index)
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                _, idx = stack.pop()
                res[idx] = i - idx
            stack.append((t, i))
        return res


s = Solution()
assert s.dailyTemperatures([30,38,30,36,35,40,28]) == [1,4,1,2,1,0,0]
assert s.dailyTemperatures([22,21,20]) == [0,0,0]
