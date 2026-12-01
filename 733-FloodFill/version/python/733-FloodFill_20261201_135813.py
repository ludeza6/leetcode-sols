# Last updated: 12/1/2026, 1:58:13 PM
1class Solution:
2    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
3        
4        og_color = image[sr][sc]
5
6        if og_color == color:
7            return image
8
9        m = len(image)
10        n = len(image[0])
11
12        def dfs(r, c):
13            if r < 0 or r >= m or c < 0 or c >= n:
14                return
15            if image[r][c] != og_color:
16                return
17            
18            image[r][c] = color
19            dfs(r - 1, c)
20            dfs(r + 1, c)
21            dfs(r, c-1)
22            dfs(r, c+1)
23
24        dfs(sr,sc)
25        return image