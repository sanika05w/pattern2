"""
Pattern 27: 0-1 Alternating Triangle
Idea: Each row ends with 1. Use (i + j) % 2 to flip between 1 and 0.

Sample output (n = 5):
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*[(i + j) % 2 for j in range(i)])
