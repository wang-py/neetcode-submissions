import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def dist(p):
            return p[0] ** 2 + p[1] ** 2
        res = []

        for p in points:
            d = dist(p)
            if len(res) < k:
                heapq.heappush_max(res, (d, p))
            elif d < res[0][0]:
                heapq.heapreplace_max(res, (d, p))

        return [x[1] for x in res]