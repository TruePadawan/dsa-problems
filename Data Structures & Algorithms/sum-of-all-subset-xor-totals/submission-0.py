class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        self.all_xors = []
        self.nums = sorted(nums)

        for i in range(len(nums)):
            num = self.nums[i]
            self.backtrack(num, i + 1)
        return sum(self.all_xors)
    
    def backtrack(self, current_xor: int, index: int):
        if index >= len(self.nums):
            self.all_xors.append(current_xor)
            return
        num = self.nums[index]
        self.backtrack(current_xor ^ num, index + 1)
        new_idx = index + 1
        self.backtrack(current_xor, new_idx)