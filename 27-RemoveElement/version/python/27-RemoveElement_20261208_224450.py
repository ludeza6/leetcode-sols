# Last updated: 12/8/2026, 10:44:50 PM
1class Solution:
2    def removeElement(self, nums: list[int], val: int) -> int:
3        
4        i = 0
5
6        for num in nums:
7            if num != val:
8                nums[i] = num
9                i += 1
10        return i