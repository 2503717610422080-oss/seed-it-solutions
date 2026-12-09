"""
Problem: ADVPPY177 - Build a Custom Iterator
Category: Iterators
Difficulty: Easy
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-09
Language: python
Score: 100%
"""

import sys
class square:
    def __init__(self,n):   
        self.n=n
        self.current=1

    def __iter__(self):
         return self

    def __next__(self):
        if self.current<=self.n:
            result=self.current**2
            self.current+=1
            return result
        else:
            raise StopIteration
def solve():
    data = sys.stdin.read().splitlines()
    n=int(data[0])
    print(*square(n))# Implement the required Python solution.

if __name__ == '__main__':
    solve()
