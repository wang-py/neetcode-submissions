class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

def build_trie(words: List[str]) -> TrieNode:
    root = TrieNode()
    for word in words:
        current = root
        for letter in word:
            if letter not in current.children:
                node = TrieNode()
                current.children[letter] = node
            current = current.children[letter]
            
        current.end = True
    
    return root

    
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = set()
        r, c = len(board), len(board[0])
        root = build_trie(words)
        path = []
        def explore(row, col, node, path):
            if row < 0 or col < 0 or row == r or col == c:
                return
            if (row, col) in path:
                return
            letter = board[row][col]
            if letter not in node.children:
                return
            
            word.append(letter)
            current = node.children[letter]
            path.append((row, col))
            if current.end:
                res.add("".join(word))
            
            explore(row, col + 1, current, path)
            explore(row, col - 1, current, path)
            explore(row + 1, col, current, path)
            explore(row - 1, col, current ,path)
            path.pop()
            word.pop()

        for i in range(r):
            for j in range(c):
                word = []
                explore(i, j, root, path)
        
        return list(res)

