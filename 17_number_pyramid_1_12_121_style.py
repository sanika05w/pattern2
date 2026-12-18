"""
Pattern 17: Number Pyramid (1 12 121 style)
Idea: Go up from 1 to i, then come back down to 1. Use n up to 9.

Sample output (n = 5):
    1
   121
  12321
 1234321
123454321
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    up = ''.join(str(j) for j in range(1, i + 1))
    down = ''.join(str(j) for j in range(i - 1, 0, -1))
    print(' ' * (n - i) + up + down)
