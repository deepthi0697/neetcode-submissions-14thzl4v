class Solution:
    def islandFinder(self,grid,visit,r,c):
        ROWS,COLS = len(grid), len(grid[0])
        if min(r,c) < 0 or r == ROWS or c == COLS or (r,c) in visit or grid[r][c] == "0":
            return 
        
        visit.add((r,c))
        self.islandFinder(grid,visit,r+1,c,)
        self.islandFinder(grid,visit,r-1,c,)
        self.islandFinder(grid,visit,r,c+1)
        self.islandFinder(grid,visit,r,c-1)

            
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        count = 0
        visit = set()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visit:
                    count += 1
                    self.islandFinder(grid, visit, r, c,)

        return count