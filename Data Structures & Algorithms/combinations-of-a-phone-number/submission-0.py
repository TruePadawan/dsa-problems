class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        self.lookup = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }
        self.ans = []
        self.digits = digits
        self.backtrack(0, "")
        return self.ans
    
    def backtrack(self, idx: int, curr_str: str):
        if idx >= len(self.digits):
            self.ans.append(curr_str)
            return
        
        curr_digit = self.digits[idx]
        chars = self.lookup[curr_digit]

        for char in chars:
            self.backtrack(idx + 1, curr_str + char)