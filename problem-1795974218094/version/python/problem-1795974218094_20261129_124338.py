# Last updated: 11/29/2026, 12:43:38 PM
1class Solution:
2    def numberGame(self, nums: List[int]) -> List[int]:
3        
4        arr = []
5
6        while len(nums) != 0:
7
8            min1 = min(nums)
9            nums.remove(min1)
10            min2 = min(nums)
11            nums.remove(min2)
12
13            # part 2
14            arr.append(min2)
15            arr.append(min1)
16        
17        return arr