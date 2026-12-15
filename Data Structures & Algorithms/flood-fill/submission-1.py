class Solution:
    def modify(self,image,sr,sc,color,startingPixel, visit ):
        ROWS,COLS = len(image), len(image[0])
        if sr == ROWS or sc == COLS or min(sr,sc) < 0 or (sr,sc) in visit:
            return
        if image[sr][sc] == startingPixel:
            image[sr][sc] = color
            visit.add((sr,sc))
        else:
            return
        
        self.modify(image,sr+1,sc,color,startingPixel, visit)
        self.modify(image,sr-1,sc,color,startingPixel, visit)
        self.modify(image,sr,sc+1,color,startingPixel, visit)
        self.modify(image,sr,sc-1,color,startingPixel, visit)

        return image

    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        startingPixel = image[sr][sc]
        return self.modify(image,sr,sc,color,startingPixel, set())

        