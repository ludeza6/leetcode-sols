# Last updated: 11/29/2026, 12:58:39 PM
1class Solution:
2    def mostWordsFound(self, sentences: list[str]) -> int:
3        counts = []
4
5        for sentence in sentences:
6            length = len(sentence.split(" "))
7            counts.append(length)
8
9        return max(counts)