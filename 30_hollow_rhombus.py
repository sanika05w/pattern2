"""
Pattern 30: Hollow Rhombus
Idea: Top and bottom rows are full. Middle rows have stars only at the ends.

Sample output (n = 5):
    *****
   *   *
  *   *
 *   *
*****
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    if i == 1 or i == n:
        print(' ' * (n - i) + '*' * n)
    else:
        print(' ' * (n - i) + '*' + ' ' * (n - 2) + '*')
