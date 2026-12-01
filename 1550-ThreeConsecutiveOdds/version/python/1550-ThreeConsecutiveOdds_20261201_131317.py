# Last updated: 12/1/2026, 1:13:17 PM
1class Solution:
2    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
3        
4        if len(arr) < 3:
5            return False
6
7        left = 0
8        right = 0
9
10        while right < len(arr):
11
12
13            if arr[right] % 2 != 0:
14                right += 1
15                
16                if right - left == 3:
17                    return True
18
19            elif arr[right] % 2 == 0:
20                right += 1
21                left = right
22
23        return False