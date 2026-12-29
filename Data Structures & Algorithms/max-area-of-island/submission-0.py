class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.visited_pos = set()
        self.max_area = 0
        self.grid = grid
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                pos = (x, y)
                if grid[y][x] == 0 or pos in self.visited_pos:
                    continue
                area = self.dfs(pos)
                self.max_area = max(self.max_area, area)
        return self.max_area
    
    def dfs(self, pos: Tuple[int, int]):
        x, y = pos
        if y < 0 or y >= len(self.grid) or x < 0 or x >= len(self.grid[0]):
            return 0
        if pos in self.visited_pos or self.grid[y][x] == 0:
            return 0
        self.visited_pos.add(pos)

        l = self.dfs((pos[0] - 1, pos[1]))
        r = self.dfs((pos[0] + 1, pos[1]))
        u = self.dfs((pos[0], pos[1] - 1))
        d = self.dfs((pos[0], pos[1] + 1))

        return 1 + l + r + u + d