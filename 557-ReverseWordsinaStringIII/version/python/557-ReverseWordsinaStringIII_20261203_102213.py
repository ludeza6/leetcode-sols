# Last updated: 12/3/2026, 10:22:13 AM
1class Solution:
2    def reverseWords(self, s: str) -> str:
3        
4        words = s.split(" ")
5
6        for i in range(len(words)):
7            words[i] = words[i][::-1]
8
9        return " ".join(words)