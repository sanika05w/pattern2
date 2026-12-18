"""
Pattern 39: Checkerboard
Idea: If (row + column) is even print '#', otherwise print '.'.

Sample output (n = 5):
# . # . #
. # . # .
# . # . #
. # . # .
# . # . #
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    print(' '.join('#' if (i + j) % 2 == 0 else '.' for j in range(n)))
