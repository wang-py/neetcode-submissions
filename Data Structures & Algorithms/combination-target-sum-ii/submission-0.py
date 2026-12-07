class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                res.append(path.copy())
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                num = candidates[i]
                if num > remaining:
                    break
                path.append(num)
                backtrack(i + 1, remaining - num)
                path.pop()
        
        backtrack(0, target)

        return res