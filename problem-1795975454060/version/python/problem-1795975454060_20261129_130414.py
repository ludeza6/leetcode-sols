# Last updated: 11/29/2026, 1:04:14 PM
1class Solution:
2    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
3        
4        target_met = 0
5
6        for time in hours:
7            if time >= target:
8                target_met += 1
9        return target_met