class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        combos = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", 
                  "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
        res = []
        path = []
        if not digits:
            return res
        n = len(digits)
        def dfs(i):
            if i == n:
                res.append(''.join(path))
                return
            for letter in combos[digits[i]]:
                path.append(letter)
                dfs(i + 1)
                path.pop()
        
        dfs(0)

        return res