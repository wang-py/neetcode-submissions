class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        arrive = [0] * (len(cost) + 1)

        for i in range(2, len(cost) + 1):
            arrive[i] = min(arrive[i - 2] + cost[i - 2], arrive[i - 1] + cost[i - 1])
        
        return arrive[-1]