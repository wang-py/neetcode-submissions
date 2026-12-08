class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        def dfs(nums):
            if len(nums) == len(perm):
                res.append(perm.copy())
                return
            for i in range(len(nums)):
                if nums[i] in perm:
                    continue
                perm.append(nums[i])
                dfs(nums)
                perm.pop()
        
        dfs(nums)

        return res