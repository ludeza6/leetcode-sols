# Last updated: 11/29/2026, 8:48:10 PM
1class Solution:
2    def sumOfMultiples(self, n: int) -> int:
3        
4        nums = []
5
6        for i in range(1, n + 1):
7            if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
8                nums.append(i)
9        
10        return sum(nums)