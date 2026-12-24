from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        traverse through each node
        keep track of visited set and number of islands
        if land node && not visited: incremenet islands and traverse all connected land nodes using dfs or bfs 
        return num of islands

        this is bfs implementation
        """

        if not grid or not grid[0]:
            return 0

        visited = set() # set[tuple[int, int]]
        num_of_islands = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if (row, col) not in visited and grid[row][col] == "1":
                    num_of_islands += 1
                    visited.add((row, col))
                    queue = deque([(row, col)]) # queue of tuple[int, int]'s

                    while queue:
                        cr, cc = queue.popleft()
                        for dr, dc in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                            nr, nc = cr + dr, cc + dc
                            if (
                                0 <= nr < len(grid)
                                and 0 <= nc < len(grid[0])
                                and grid[nr][nc] == "1"
                                and (nr, nc) not in visited
                            ):                      
                                visited.add((nr, nc))
                                queue.append((nr, nc))

        return num_of_islands
