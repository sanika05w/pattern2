"""
Pattern 26: Left Half Diamond
Idea: Same as the half diamond, but each row is right-aligned.

Sample output (n = 5):
    *
   **
  ***
 ****
*****
 ****
  ***
   **
    *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(' ' * (n - i) + '*' * i)
for i in range(n - 1, 0, -1):
    print(' ' * (n - i) + '*' * i)
