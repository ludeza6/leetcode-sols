# Last updated: 11/30/2026, 12:35:48 PM
1class Solution:
2    def judgeCircle(self, moves: str) -> bool:
3        
4        horiz = 0
5        vert = 0
6
7        for char in moves:
8            if char == "U":
9                vert += 1
10            elif char == "D":
11                vert -= 1
12            elif char == "L":
13                horiz -= 1
14            elif char == "R":
15                horiz += 1
16
17        return horiz == vert == 0