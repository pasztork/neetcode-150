class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        from collections import defaultdict
        groups = defaultdict(list)
        [groups[''.join(sorted(s))].append(s) for s in strs]
        return list(groups.values())


def compare(a: list[str], b: list[str]) -> bool:
    from collections import Counter
    lists_a = Counter(tuple(sorted(lst)) for lst in a)
    lists_b = Counter(tuple(sorted(lst)) for lst in b)
    return lists_a == lists_b


s = Solution()
strs = ["act", "pots", "tops", "cat", "stop", "hat"]
assert compare(s.groupAnagrams(strs), [["hat"], ["act", "cat"], ["stop", "pots", "tops"]])
strs = ["x"]
assert compare(s.groupAnagrams(strs), [["x"]])
strs = [""]
assert compare(s.groupAnagrams(strs), [[""]])
