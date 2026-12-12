class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.all_subsets = []
        self.nums = nums
        self.recursive([], 0)
        return self.all_subsets
    
    def recursive(self, subset: List[int], index: int):
        if index >= len(self.nums):
            self.all_subsets.append(subset)
            return

        self.recursive([*subset, self.nums[index]], index + 1)
        self.recursive(list(subset), index + 1)