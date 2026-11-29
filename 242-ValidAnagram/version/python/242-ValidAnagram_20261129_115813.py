# Last updated: 11/29/2026, 11:58:13 AM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        
4        if len(s) != len(t):
5            return False
6
7
8        count = {}
9
10        for ch in s:
11            count[ch] = count.get(ch, 0) + 1
12
13        for ch in t:
14            count[ch] = count.get(ch, 0) - 1
15
16        return all(count.get(ch) == 0 for ch in count)