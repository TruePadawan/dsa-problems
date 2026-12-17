class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.s = s
        self.ans = []
        for i in range(len(s)):
            self.backtrack(0, i, [])
        return self.ans
    
    def backtrack(self, start: int, end: int, substrings: List[str]):
        curr_substr = self.s[start:end+1]
        if self.is_palindrome(curr_substr) is False:
            return
        
        substrings.append(curr_substr)
        # At the end
        if end == len(self.s) - 1:
            self.ans.append(substrings)
        
        for i in range(end+1, len(self.s)):
            self.backtrack(end+1, i, list(substrings))
        

    def is_palindrome(self, string: str) -> bool:
        return string == string[::-1]    