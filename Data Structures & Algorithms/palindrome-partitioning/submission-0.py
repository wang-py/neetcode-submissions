class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []
        n = len(s)
        def dfs(start):
            if start == n:
                res.append(path.copy())
                return
            for end in range(start + 1, n + 1):
                if is_palindrome(start, end - 1):
                    path.append(s[start:end])
                    dfs(end)
                    path.pop()

        def is_palindrome(start, end):
            while start < end:
                if s[start] != s[end]:
                    return False

                start += 1
                end -= 1
            
            return True
        
        dfs(0)

        return res