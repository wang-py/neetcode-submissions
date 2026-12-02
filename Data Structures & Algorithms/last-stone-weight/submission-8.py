import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) >= 2:
            top1 = heapq.heappop_max(stones)
            top2 = heapq.heappop_max(stones)
            if top1 > top2:
                res = top1 - top2
                heapq.heappush_max(stones, res)
            elif top1 == top2:
                res = 0
                continue
        
        if len(stones) > 0:
            res = stones[0]

        return res
        