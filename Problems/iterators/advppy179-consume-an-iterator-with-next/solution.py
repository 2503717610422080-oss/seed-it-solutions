"""
Problem: ADVPPY179 - Consume an Iterator with next()
Category: Iterators
Difficulty: Medium
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-09
Language: python
Score: 100%
"""

import sys

def solve():
    data = sys.stdin.read().split()
    n=int(data[0])
    k=int(data[1])# Implement the required Python solution.
    it=iter(range(1,n+1))
    count=0
    while count<k:
        print(next(it),end=' ')
        count+=1

if __name__ == '__main__':
    solve()
