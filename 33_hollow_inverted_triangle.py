"""
Pattern 33: Hollow Inverted Triangle
Idea: Top row full, bottom is one star, middle rows only have the two ends.
Sample output (n = 5):
* * * * *
*     *
*   *
* *
*
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n, 0, -1):
    if i == n:
        print('* ' * n)
    elif i == 1:
        print('*')
    else:
        print('* ' + '  ' * (i - 2) + '*')
