class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.target = target
        self.nums = nums
        self.ans = []

        self.backtrack([], 0)
        return self.ans
    
    def backtrack(self, subset: List[int], index: int):
        curr_sum = sum(subset)
        if curr_sum == self.target:
            self.ans.append(subset)
            return
        
        if curr_sum > self.target:
            return
        
        for i in range(index, len(self.nums)):
            num = self.nums[i]
            self.backtrack([*subset, num], i)