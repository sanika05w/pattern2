"""
Pattern 34: Hollow Inverted Pyramid
Idea: Top row full, then rows with 2 stars getting closer, ends with one star.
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
        print(' ' * (n - 1) + '*')
    else:
        print(' ' * (n - i) + '*' + ' ' * (2 * i - 3) + '*')
