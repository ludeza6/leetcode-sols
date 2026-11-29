# Last updated: 11/29/2026, 1:02:34 PM
1class Solution:
2    def firstPalindrome(self, words: list[str]) -> str:
3        
4        for word in words:
5            if word == word[::-1]:
6                return word
7        return ""