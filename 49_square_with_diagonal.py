"""
Pattern 49: Square with Diagonal
Idea: Border stars, plus a star where row == column.


Sample output (n = 5):
* * * * *
* *     *
*   *   *
*     * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    row = ''
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1 or i == j:
            row += '* '
        else:
            row += '  '
    print(row)
