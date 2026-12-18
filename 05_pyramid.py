"""
Pattern 5: Pyramid
Idea: Row i has (n - i) spaces and then i stars with a space after each.

Sample output (n = 5):
    *
   * *
  * * *
 * * * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(' ' * (n - i) + '* ' * i)
