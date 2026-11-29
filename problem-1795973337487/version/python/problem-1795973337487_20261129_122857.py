# Last updated: 11/29/2026, 12:28:57 PM
1class Solution:
2    def firstUniqChar(self, s: str) -> int:
3        
4        counts = {}
5
6        for char in s:
7            counts[char] = counts.get(char, 0) + 1
8
9        for i, char in enumerate(s):
10            if counts[char] == 1:
11                return i
12
13        return -1