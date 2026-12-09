class TrieNode:
    def __init__(self):
        self.isFinal = False
        self.characters = {}

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.characters:
                curr.characters[c] = TrieNode()
            curr = curr.characters[c]

        curr.isFinal = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if c not in curr.characters:
                return False
            curr = curr.characters[c]

        if not curr.isFinal:
            return False
        return True

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if c not in curr.characters:
                return False
            curr = curr.characters[c]

        return True
        