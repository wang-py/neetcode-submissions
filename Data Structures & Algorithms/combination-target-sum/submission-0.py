class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                res.append(path.copy())
                return
            
            for i in range(start, len(nums)):
                num = nums[i]
                if num > remaining:
                    break
                path.append(num)
                backtrack(i, remaining - num)
                path.pop()
        
        backtrack(0, target)

        return res