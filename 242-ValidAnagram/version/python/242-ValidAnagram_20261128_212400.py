# Last updated: 11/28/2026, 9:24:00 PM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        
4        LS = list(s)
5        LT = list(t)
6
7        return sorted(LS) == sorted(LT)