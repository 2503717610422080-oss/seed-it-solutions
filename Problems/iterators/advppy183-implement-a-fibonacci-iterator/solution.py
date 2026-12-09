"""
Problem: ADVPPY183 - Implement a Fibonacci Iterator
Category: Iterators
Difficulty: Medium
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-09
Language: python
Score: 100%
"""

import sys
def f(l):
    count=1
    a=0
    b=1
    if count<=l:
        yield 0
        count+=1
    if count<=l:
        yield 1
        count+=1
    while count<=l:
        count+=1
        c=a+b
        a=b
        b=c
        yield c
        
def solve():
    data = sys.stdin.read().splitlines()
    n=int(data[0])
    print(*f(n))# Implement the required Python solution.

if __name__ == '__main__':
    solve()
