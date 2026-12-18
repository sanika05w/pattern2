"""
Pattern 3: Right-Aligned Triangle
Idea: Print spaces first (2 per missing star), then the stars.

Sample output (n = 5):
        *
      * *
    * * *
  * * * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print('  ' * (n - i) + '* ' * i)
