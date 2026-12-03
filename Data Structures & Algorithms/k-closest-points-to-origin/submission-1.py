import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def dist(p1, p2):
            return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2
        res = []

        heapq.heapify_max(res)

        for i, p in enumerate(points):
            d = dist(p, [0, 0])
            if len(res) < k:
                heapq.heappush_max(res, (d, p))
            elif d < res[0][0]:
                heapq.heapreplace_max(res, (d, p))

        return [x[1] for x in res]