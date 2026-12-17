class Solution:
    def isValid(self, s: str) -> bool:
        from collections import deque
        q = deque([])
        for c in s:
            if c in '([{':
                q.append(c)
            elif not q:
                return False
            else:
                p = q.pop()
                if (c == ')' and p != '(') or (c == ']' and p != '[') or (c == '}' and p != '{'):
                    return False
        return not q


s = Solution()
assert s.isValid('[]')
assert s.isValid('([{}])')
assert not s.isValid('[(])')
