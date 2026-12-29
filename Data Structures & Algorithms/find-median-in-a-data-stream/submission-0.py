import heapq

class MedianFinder:

    def __init__(self):
        self.lower = []
        self.upper = []

    def addNum(self, num: int) -> None:
        if self.lower and self.upper:
            if num > self.lower[0]:
                heapq.heappush(self.upper, num)
            else:
                heapq.heappush_max(self.lower, num)
        else:
            heapq.heappush(self.upper, num)
        
        lower_c = len(self.lower)
        upper_c = len(self.upper)
        total = lower_c + upper_c
        
        if lower_c > total // 2:
            heapq.heappush(self.upper, heapq.heappop_max(self.lower))
        elif upper_c > total - total // 2:
            heapq.heappush_max(self.lower, heapq.heappop(self.upper))

    def findMedian(self) -> float:
        is_even = (len(self.lower) + len(self.upper)) % 2 == 0
        if not is_even:
            return self.upper[0]
        else:
            if self.lower and self.upper:
                return (self.lower[0] + self.upper[0]) / 2.0
        return
        
        