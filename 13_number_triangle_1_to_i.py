"""
Pattern 13: Number Triangle (1 to i)
Idea: Row i prints numbers from 1 to i.

Sample output (n = 5):
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*range(1, i + 1))
