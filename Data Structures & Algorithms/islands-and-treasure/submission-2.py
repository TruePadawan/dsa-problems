class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        self.grid = grid
        queue = deque()
        visited_pos = set()

        for y in range(len(grid)):
            for x in range(len(grid[y])):
                pos = (x, y)
                if grid[y][x] == 0:
                    queue.append((pos, 0))
                    visited_pos.add(pos)
        
        while len(queue) > 0:
            pos, dist = queue.popleft()

            neighbors = [
                (pos[0] - 1, pos[1]),
                (pos[0] + 1, pos[1]),
                (pos[0], pos[1]- 1),
                (pos[0], pos[1] + 1)
            ]

            for neighbor in neighbors:
                x, y = neighbor
                if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[0]):
                    continue

                cell = self.get_cell(neighbor)
                is_land_cell = cell != -1 and cell != 0
                if neighbor not in visited_pos and is_land_cell:
                    self.update_cell(neighbor, dist + 1)
                    visited_pos.add(neighbor)
                    queue.append((neighbor, dist + 1))

    
    def get_cell(self, pos: tuple[int, int]):
        x, y = pos
        return self.grid[y][x]
    
    def update_cell(self, pos: tuple[int, int], val: int):
        self.grid[pos[1]][pos[0]] = val