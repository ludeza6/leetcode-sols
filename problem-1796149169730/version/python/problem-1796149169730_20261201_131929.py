# Last updated: 12/1/2026, 1:19:29 PM
1class Solution:
2    def arraySign(self, nums: list[int]) -> int:
3        
4        def signFunc(x):
5
6            if x > 0:
7                return 1
8            elif x < 0:
9                return -1
10            return 0
11
12
13        result = 1
14
15        for num in nums:
16            result *= num
17        
18        return signFunc(result)