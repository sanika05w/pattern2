"""
Pattern 29: Rhombus (Parallelogram)
Idea: Each row has n stars, shifted right by one space less each time.

Sample output (n = 5):
    * * * * *
   * * * * *
  * * * * *
 * * * * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(' ' * (n - i) + '* ' * n)
