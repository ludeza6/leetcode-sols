# Last updated: 12/1/2026, 10:52:53 PM
1class Solution:
2    def findDuplicate(self, nums: list[int]) -> int:
3        seen = set()
4
5        for num in nums:
6            if num in seen:
7                return num
8            seen.add(num)
9