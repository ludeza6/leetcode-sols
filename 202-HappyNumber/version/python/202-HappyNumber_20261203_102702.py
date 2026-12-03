# Last updated: 12/3/2026, 10:27:02 AM
1class Solution:
2    def isHappy(self, n: int) -> bool:
3
4        seen = set()
5
6        while n != 1:
7            
8            num = str(n)
9            total = 0
10
11            for digit in num:
12                total += int(digit) ** 2
13            
14            if total in seen:
15                return False
16
17            n = total
18            seen.add(n)
19        
20        return True