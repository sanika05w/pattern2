"""
Pattern 10: Hollow Right Triangle
Idea: First and last row are full. Middle rows have only 2 stars (start and end).

Sample output (n = 5):
*
* *
*   *
*     *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    if i == 1 or i == n:
        print('* ' * i)
    else:
        print('* ' + '  ' * (i - 2) + '*')
