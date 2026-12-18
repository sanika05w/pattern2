"""
Pattern 7: Diamond
Idea: Pyramid on top, inverted pyramid at the bottom (skip the middle row twice).

Sample output (n = 5):
    *
   * *
  * * *
 * * * *
* * * * *
 * * * *
  * * *
   * *
    *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(' ' * (n - i) + '* ' * i)
for i in range(n - 1, 0, -1):
    print(' ' * (n - i) + '* ' * i)
