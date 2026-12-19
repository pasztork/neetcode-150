class PrefixTree:

    def __init__(self):
        self.root = [dict(), False]

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr[0]:
                curr[0][c] = [dict(), False]
            curr = curr[0][c]
        curr[1] = True

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr[0]:
                return False
            curr = curr[0][c]
        return curr[1]

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr[0]:
                return False
            curr = curr[0][c]
        return True


prefix_tree = PrefixTree()
prefix_tree.insert('dog')
assert prefix_tree.search('dog')
assert not prefix_tree.search('do')
assert prefix_tree.startsWith('do')
prefix_tree.insert('do')
assert prefix_tree.search('do')
