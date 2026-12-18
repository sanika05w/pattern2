"""
Pattern 4: Inverted Right-Aligned Triangle
Idea: Rows go down from n to 1; spaces grow as stars shrink.

Sample output (n = 5):
* * * * *
  * * * *
    * * *
      * *
        *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n, 0, -1):
    print('  ' * (n - i) + '* ' * i)
