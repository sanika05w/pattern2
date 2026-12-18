"""
Pattern 11: Hollow Pyramid
Idea: Top is one star, bottom row is full, middle rows have 2 stars with gap.

Sample output (n = 5):
    *
   * *
  *   *
 *     *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    if i == 1:
        print(' ' * (n - i) + '*')
    elif i == n:
        print('* ' * n)
    else:
        print(' ' * (n - i) + '*' + ' ' * (2 * i - 3) + '*')
