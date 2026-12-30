class TrieNode:
    def __init__(self):
        self.children = {}
        self.isLastChar = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode() 

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isLastChar = True

    def dfs(self, index, r, word: str) -> bool:
        curr = r
        for i in range(index, len(word)):
            c = word[i]
            if c == '.':
                for child in curr.children.values():
                    if self.dfs(i + 1, child, word):
                        return True
                return False
            else:
                if c not in curr.children:
                    return False
                curr = curr.children[c]
        return curr.isLastChar

    def search(self, word: str) -> bool:
        return self.dfs(0, self.root, word)
        