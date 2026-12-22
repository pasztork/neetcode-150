class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        ops = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: int(a / b),
        }
        for t in tokens:
            if t in ops:
                b, a = stack.pop(), stack.pop()
                stack.append(ops[t](a, b))
            else:
                stack.append(int(t))
        return stack[0]


s = Solution()
assert s.evalRPN(['1','2','+','3','*','4','-']) == 5
assert s.evalRPN(['10','6','9','3','+','-11','*','/','*','17','+','5','+']) == 22
