"""
Pattern 43: K Pattern
Idea: Left column is always a star. The second star moves towards the middle then away.

Sample output (n = 5):
*   *
*  *
* *
**
*
**
* *
*  *
*   *
"""

n = int(input("Enter n (size of pattern): "))

mid = n - 1
for i in range(2 * mid + 1):
    d = abs(mid - i)
    if d == 0:
        print('*')
    else:
        print('*' + ' ' * (d - 1) + '*')
