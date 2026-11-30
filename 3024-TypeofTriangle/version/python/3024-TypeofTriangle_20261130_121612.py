# Last updated: 11/30/2026, 12:16:12 PM
1class Solution:
2    def triangleType(self, nums: List[int]) -> str:
3        
4        if nums[0] + nums[1] > nums[2] and nums[1] + nums[2] > nums[0] and nums[2] + nums[0] > nums[1]:
5
6            if len(set(nums)) == 1:
7                return "equilateral"
8            elif len(set(nums)) == 2:
9                return "isosceles"
10            else:
11                return "scalene"
12        
13        return "none"