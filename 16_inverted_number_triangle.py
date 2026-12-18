"""
Pattern 16: Inverted Number Triangle
Idea: Row i (going down from n) prints 1 to i.

Sample output (n = 5):
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n, 0, -1):
    print(*range(1, i + 1))
