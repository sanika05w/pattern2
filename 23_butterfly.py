"""
Pattern 23: Butterfly
Idea: Stars on the left and right, with gap in the middle. Top half grows, bottom half shrinks.

Sample output (n = 5):
*        *
**      **
***    ***
****  ****
**********
**********
****  ****
***    ***
**      **
*        *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print('*' * i + ' ' * (2 * (n - i)) + '*' * i)
for i in range(n, 0, -1):
    print('*' * i + ' ' * (2 * (n - i)) + '*' * i)
