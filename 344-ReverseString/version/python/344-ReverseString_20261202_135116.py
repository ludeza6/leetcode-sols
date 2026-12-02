# Last updated: 12/2/2026, 1:51:16 PM
1class Solution:
2    def reverseString(self, s: list[str]) -> None:
3        """
4        Do not return anything, modify s in-place instead.
5        """
6        
7        left = 0
8        right = len(s) - 1
9
10        if len(s) % 2 == 0:
11            while left - right != 1:
12                s[left], s[right] = s[right], s[left]
13                left += 1
14                right -= 1
15
16        if len(s) % 2 != 0:
17            while left != right:
18                s[left], s[right] = s[right], s[left]
19                left += 1
20                right -= 1