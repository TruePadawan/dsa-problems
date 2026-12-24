class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i in range(len(points)):
            pos = points[i]
            dist = self.dist_to_origin(pos)
            heapq.heappush(heap, (-dist, i))
            if len(heap) > k:
                heapq.heappop(heap)
        ans = []
        for dist, idx in heap:
            ans.append(points[idx])
        return ans
    
    def dist_to_origin(self, pos: List[int]):
        x = math.pow(pos[0], 2)
        y = math.pow(pos[1], 2)
        return math.sqrt(x + y)