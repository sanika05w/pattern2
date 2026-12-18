"""
Pattern 45: Z Pattern
Idea: Star on first row, last row, or on the anti-diagonal (row + column == n - 1).

Sample output (n = 5):
*****
   *
  *
 *
*****
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    row = ''
    for j in range(n):
        row += '*' if i == 0 or i == n - 1 or i + j == n - 1 else ' '
    print(row)
