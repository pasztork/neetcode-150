class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        carry = 1
        for i in range(1, len(digits) + 1):
            d = digits[-i]
            if d == 9 and carry:
                digits[-i], carry = 0, 1
            elif carry:
                digits[-i] += 1
                carry = 0
            else:
                break
        return [1] + digits if carry else digits


s = Solution()
assert s.plusOne([1, 2, 3, 4]) == [1, 2, 3, 5]
assert s.plusOne([9, 9, 9]) == [1, 0, 0, 0]
