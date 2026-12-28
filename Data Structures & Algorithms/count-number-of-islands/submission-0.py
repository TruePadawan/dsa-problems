class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.visited_pos = set()
        self.num = 0
        self.grid = grid
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                pos = (x, y)
                if grid[y][x] == "0" or pos in self.visited_pos:
                    continue
                self.num += 1
                self.dfs(pos)
        return self.num
    
    def dfs(self, pos: Tuple[int, int]):
        x, y = pos
        if y < 0 or y >= len(self.grid) or x < 0 or x >= len(self.grid[0]):
            return
        if pos in self.visited_pos or self.grid[y][x] == "0":
            return
        self.visited_pos.add(pos)

        self.dfs((pos[0] - 1, pos[1]))
        self.dfs((pos[0] + 1, pos[1]))
        self.dfs((pos[0], pos[1]- 1))
        self.dfs((pos[0], pos[1] + 1))