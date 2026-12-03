# Last updated: 12/3/2026, 10:36:55 AM
1class Solution:
2    def countPrimes(self, n: int) -> int:
3        
4        if n <= 2:
5            return 0
6        
7        primes = [True] * n
8        primes[0] = primes[1] = False
9
10        for i in range(2, int(n ** 0.5) + 1):
11            if primes[i]:
12                primes[i ** 2 : n : i] = [False] * len(range(i ** 2, n, i))
13
14        return sum(primes)