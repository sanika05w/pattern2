"""
Pattern 8: Hollow Square
Idea: Print a star only on the border: first/last row or first/last column.

Sample output (n = 5):
* * * * *
*       *
*       *
*       *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    row = ''
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            row += '* '
        else:
            row += '  '
    print(row)
