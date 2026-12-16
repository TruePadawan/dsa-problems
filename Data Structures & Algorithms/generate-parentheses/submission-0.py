class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        self.n = n
        self.ans = []
        self.backtrack(0, 0, "")
        return self.ans
    
    def backtrack(self, open_count: int, close_count: int, curr_str: str):
        if close_count > open_count or len(curr_str) > 2 * self.n:
            return
        
        if len(curr_str) == 2 * self.n and open_count == close_count:
            self.ans.append(curr_str)
            return
        
        self.backtrack(open_count + 1, close_count, curr_str + "(")
        self.backtrack(open_count, close_count + 1, curr_str + ")")