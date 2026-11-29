# Last updated: 11/29/2026, 1:00:50 PM
1class Solution:
2    def countDigits(self, num: int) -> int:
3        
4        count = 0
5
6        for digit in str(num):
7            if num % int(digit) == 0:
8                count += 1
9        return count