class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []

    def addNum(self, num: int) -> None:
        if len(self.minheap) == 0 or num > self.minheap[0]:
            heapq.heappush(self.minheap, num)
        else:
            heapq.heappush_max(self.maxheap, num)
        
        if len(self.minheap) - len(self.maxheap) > 1:
            val = heapq.heappop(self.minheap)
            heapq.heappush_max(self.maxheap, val)
        elif len(self.maxheap) - len(self.minheap) > 1:
            val = heapq.heappop_max(self.maxheap)
            heapq.heappush(self.minheap, val)

    def findMedian(self) -> float:
        if len(self.minheap) > len(self.maxheap):
            return self.minheap[0]
        elif len(self.maxheap) > len(self.minheap):
            return self.maxheap[0]
        else:
            l = self.minheap[0]
            r = self.maxheap[0]
            return (l + r) / 2
        