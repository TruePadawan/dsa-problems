class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.width = len(board[0])
        self.height = len(board)
        self.ans = False
        self.board = board
        self.target = word

        for i in range(len(board)):
            for j in range(len(board[i])):
                pos = (j, i)
                if self.get_char(pos) == word[0]:
                    self.backtrack(pos, set(), word[0])
                    if self.ans == True:
                        return True
        return self.ans
    
    def backtrack(self, pos: Tuple[int, int], ignored_pos: Set, curr_str: str):
        if pos in ignored_pos:
            return
        if curr_str == self.target:
            self.ans = True
            return
        
        if len(curr_str) >= len(self.target):
            return
        
        ignored_pos.add(pos)

        if pos[1] - 1 >= 0:
            new_pos = (pos[0], pos[1] - 1)
            self.backtrack(new_pos, set(ignored_pos), curr_str + self.get_char(new_pos))
        if pos[1] + 1 < self.height:
            new_pos = (pos[0], pos[1] + 1)
            self.backtrack(new_pos, set(ignored_pos), curr_str + self.get_char(new_pos))
        if pos[0] - 1 >= 0:
            new_pos = (pos[0] - 1, pos[1])
            self.backtrack(new_pos, set(ignored_pos), curr_str + self.get_char(new_pos))
        if pos[0] + 1 < self.width:
            new_pos = (pos[0] + 1, pos[1])
            self.backtrack(new_pos, set(ignored_pos), curr_str + self.get_char(new_pos))
    
    def get_char(self, pos: Tuple[int, int]):
        return self.board[pos[1]][pos[0]]