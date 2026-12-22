from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = sorted([(p, s) for p, s in zip(position, speed)], reverse=True)
        stack = []
        for p, s in pair:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)


s = Solution()
assert s.carFleet(target=10, position=[1,4], speed=[3,2]) == 1
assert s.carFleet(target=10, position=[4,1,0,7], speed=[2,2,1,1]) == 3
assert s.carFleet(target=10, position=[3], speed=[3]) == 1
assert s.carFleet(target=10, position=[0,4,2], speed=[2,1,3]) == 1
assert s.carFleet(target=12, position=[10,8,0,5,3], speed=[2,4,1,1,3]) == 3
assert s.carFleet(target=13, position=[10,2,5,7,4,6,11], speed=[7,5,10,5,9,4,1]) == 2
