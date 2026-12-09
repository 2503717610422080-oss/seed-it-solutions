"""
Problem: ADVPPY182 - Implement a Prime Iterator
Category: Iterators
Difficulty: Medium
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-09
Language: python
Score: 100%
"""

import sys
def po(l):
    for num in range(2,l+1):
        if all(num % i!=0 for i in range(2,num)):
            yield num
def solve():
    data = sys.stdin.read().splitlines()
    n=int(data[0])
    print(*po(n))# Implement the required Python solution.

if __name__ == '__main__':
    solve()
