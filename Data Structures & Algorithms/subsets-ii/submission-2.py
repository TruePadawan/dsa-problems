class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.all_subsets = [[]]
        self.nums = sorted(nums)
        self.ignored_nums = set()

        for i in range(len(nums)):
            num = self.nums[i]
            if num not in self.ignored_nums:
                self.recursive([num], i+1)
                self.ignored_nums.add(num)

        return self.all_subsets
    
    def recursive(self, subset: List[int], index: int):
        if index >= len(self.nums):
            self.all_subsets.append(subset)
            return
        
        num = self.nums[index]
        self.recursive([*subset, num], index + 1)
        new_idx = index + 1
        while new_idx < len(self.nums) and self.nums[new_idx] == num:
            new_idx += 1
        self.recursive(list(subset), new_idx)