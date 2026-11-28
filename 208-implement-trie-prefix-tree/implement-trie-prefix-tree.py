from typing import Optional
class Trie:

    def __init__(self):
        self.root = TrieNode("/")
        

    def insert(self, word: str) -> None:
        def recursion(word: str, root: Optional['TrieNode'], i:int):
            if i==len(word):
                root.is_word = True
                return
            if word[i] not in root.children:
                root.children[word[i]] = TrieNode(word[i])
            root = root.children[word[i]]
            return recursion(word, root, i+1)
        recursion(word, self.root, 0)
        

    def search(self, word: str) -> bool:
        def recursion(word: str, root: Optional['TrieNode'], i:int):
            if i > len(word)-1 or word[i] not in root.children:
                return False
            root = root.children[word[i]]
            if i == len(word)-1 and root.is_word:
                return True
            return recursion(word, root, i+1)
        return recursion(word, self.root, 0)
        

    def startsWith(self, prefix: str) -> bool:
        def recursion(word: str, root: Optional['TrieNode'], i:int):
            if i == len(word):
                return True
            if word[i] not in root.children:
                return False
            root = root.children[word[i]]
            return recursion(word, root, i+1)
        return recursion(prefix, self.root, 0)
        
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
class TrieNode:
    key: str
    children: dict
    is_word:bool
    def __init__(self, key):
        self.key = key
        self.children = {}
        self.is_word = False
