class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        for i in range(len(nums)):
            nums[i] = -nums[i]
        heapq.heapify(nums)
        self.heap = nums
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, -val)
        removed_nums = []
        for i in range(self.k):
            removed_nums.append(heapq.heappop(self.heap))
        ans = -removed_nums[-1]
        for num in removed_nums:
            heapq.heappush(self.heap, num)
        return ans
