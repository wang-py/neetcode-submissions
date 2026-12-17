class TrieNode:
    def __init__(self) -> None:
        self.children = {}
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
    
    def traverse(self, word: str) -> Optional[TrieNode]:
        current = self.root
        for c in word:
            if c not in current.children:
                return None
            current = current.children[c]
        
        return current

    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = TrieNode()
            current = current.children[c]
        
        current.end = True

    def search(self, word: str) -> bool:
        current = self.traverse(word)
        
        return current.end if current else False
        

    def startsWith(self, prefix: str) -> bool:
        current = self.traverse(prefix)
        
        return True if current else False
        