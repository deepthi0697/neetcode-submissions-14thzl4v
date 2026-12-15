class Solution:
    def islander(self, grid,visit,r,c,count ):
        ROWS, COLS = len(grid), len(grid[0])
        if min(r,c) < 0 or r == ROWS or c == COLS or (r,c) in visit or grid[r][c]==0:
            return 0
       
        
        visit.add((r,c))

        down = self.islander(grid,visit,r+1,c,count)
        up =self.islander(grid,visit,r-1,c,count)
        right =self.islander(grid,visit,r,c+1,count)
        left =self.islander(grid,visit,r,c-1,count)


        return 1 + down + up + right + left
        
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        maxArea = 0
        count = 0
        area = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visit:
                    area = self.islander(grid,visit,r,c,0)
                    maxArea = max(maxArea, area)
        
        return maxArea
        