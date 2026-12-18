"""
Pattern 18: Pascal's Triangle
Idea: Each number is a combination C(row, k). Center each row.

Sample output (n = 5):
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
"""

n = int(input("Enter n (size of pattern): "))

from math import comb

rows = [' '.join(str(comb(i, k)) for k in range(i + 1)) for i in range(n)]
width = len(rows[-1])
for r in rows:
    print(r.center(width))
