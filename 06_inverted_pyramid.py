"""
Pattern 6: Inverted Pyramid
Idea: Reverse the row order of the pyramid.

Sample output (n = 5):
* * * * *
 * * * *
  * * *
   * *
    *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n, 0, -1):
    print(' ' * (n - i) + '* ' * i)
