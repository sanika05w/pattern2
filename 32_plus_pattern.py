"""
Pattern 32: Plus Pattern
Idea: Star on the middle row or the middle column.

Sample output (n = 5):
  *
  *
*****
  *
  *
"""

n = int(input("Enter n (size of pattern): "))

mid = n // 2
for i in range(n):
    row = ''
    for j in range(n):
        row += '*' if i == mid or j == mid else ' '
    print(row)
