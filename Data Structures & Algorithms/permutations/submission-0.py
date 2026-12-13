class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.ans = []
        
        self.backtrack([], nums)
        
        return self.ans
    
    def backtrack(self, subset: List[int], options: List[int]):
        if len(options) == 0:
            self.ans.append(subset)
            return
        
        for num in options:
            self.backtrack([*subset, num], [item for item in options if item != num])