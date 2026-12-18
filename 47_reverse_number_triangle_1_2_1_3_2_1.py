"""
Pattern 47: Reverse Number Triangle (1 / 2 1 / 3 2 1)
Idea: Row i counts down from i to 1.

Sample output (n = 5):
1
2 1
3 2 1
4 3 2 1
5 4 3 2 1
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*range(i, 0, -1))
