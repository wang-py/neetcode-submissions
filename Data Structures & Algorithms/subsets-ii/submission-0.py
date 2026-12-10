class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []

        subset = []
        def dfs(i):
            if i >= len(nums):
                ss = sorted(subset)
                if not any(sorted(p) == ss for p in res):
                    res.append(ss.copy())
                return

            # decision to include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)

        dfs(0)

        return res
            
