"""
Pattern 12: Hollow Diamond
Idea: Hollow pyramid on top and hollow inverted pyramid at bottom.

Sample output (n = 5):
    *
   * *
  *   *
 *     *
*       *
 *     *
  *   *
   * *
    *
"""

n = int(input("Enter n (size of pattern): "))

def row(i):
    if i == 1:
        return ' ' * (n - i) + '*'
    return ' ' * (n - i) + '*' + ' ' * (2 * i - 3) + '*'

for i in range(1, n + 1):
    print(row(i))
for i in range(n - 1, 0, -1):
    print(row(i))
