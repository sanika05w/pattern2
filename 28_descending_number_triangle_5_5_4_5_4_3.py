"""
Pattern 28: Descending Number Triangle (5 / 5 4 / 5 4 3)
Idea: Row i starts from n and goes down i numbers.

Sample output (n = 5):
5
5 4
5 4 3
5 4 3 2
5 4 3 2 1
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*range(n, n - i, -1))
