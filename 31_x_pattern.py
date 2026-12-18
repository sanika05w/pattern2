"""
Pattern 31: X Pattern
Idea: Star when row == column (main diagonal) or row + column == n - 1 (other diagonal).
Sample output (n = 5):
*   *
 * *
  *
 * *
*   *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    row = ''
    for j in range(n):
        row += '*' if i == j or i + j == n - 1 else ' '
    print(row)
