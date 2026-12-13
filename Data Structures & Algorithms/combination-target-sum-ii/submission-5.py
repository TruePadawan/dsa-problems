class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.target = target
        self.nums = sorted(candidates)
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
        
        ignored_branches = set()
        
        for i in range(index, len(self.nums)):
            num = self.nums[i]
            if num in ignored_branches:
                continue
            self.backtrack([*subset, num], i+1)
            ignored_branches.add(num)