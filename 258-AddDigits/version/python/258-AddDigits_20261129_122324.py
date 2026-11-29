# Last updated: 11/29/2026, 12:23:24 PM
1class Solution:
2    def addDigits(self, num: int) -> int:
3        
4        if len(str(num)) == 1:
5            return num
6        
7        newnum = 0
8        for digit in str(num):
9            newnum += int(digit)
10
11        return self.addDigits(newnum)