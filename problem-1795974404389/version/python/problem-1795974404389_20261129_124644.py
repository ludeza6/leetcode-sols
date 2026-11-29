# Last updated: 11/29/2026, 12:46:44 PM
1class Solution:
2    def numberGame(self, nums: List[int]) -> List[int]:
3        
4        nums.sort()
5
6        for i in range(0, len(nums), 2):
7            nums[i], nums[i + 1] = nums[i + 1], nums[i]
8        return nums