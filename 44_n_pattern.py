"""
Pattern 44: N Pattern
Idea: Star on first column, last column, or on the diagonal (row == column).

Sample output (n = 5):
*   *
**  *
* * *
*  **
*   *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    row = ''
    for j in range(n):
        row += '*' if j == 0 or j == n - 1 or i == j else ' '
    print(row)
