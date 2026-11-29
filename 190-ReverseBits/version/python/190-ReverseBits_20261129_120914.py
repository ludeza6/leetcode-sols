# Last updated: 11/29/2026, 12:09:14 PM
1class Solution:
2    def reverseBits(self, n: int) -> int:
3        binary = bin(n)[2:].zfill(32)
4        rev_bin = binary[::-1]
5
6        return int(rev_bin, 2)