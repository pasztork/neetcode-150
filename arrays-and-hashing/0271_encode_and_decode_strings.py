class Solution:

    def encode(self, strs: list[str]) -> str:
        return ''.join([f'{len(word)}#{word}' for word in strs])

    def decode(self, s: str) -> list[str]:
        res, i, tmp = [], 0, ''
        while i < len(s):
            if s[i] == '#':
                res.append(s[i + 1 : i + 1 + int(tmp)])
                i, tmp = i + 1 + int(tmp), ''
            else:
                tmp += s[i]
                i += 1
        return res



s = Solution()
assert sorted(s.decode(s.encode(['Hello', 'World']))) == ['Hello', 'World']
assert sorted(s.decode(s.encode(['']))) == ['']
assert s.decode(s.encode([])) == []
assert s.decode(s.encode(['', ''])) == ['', '']
