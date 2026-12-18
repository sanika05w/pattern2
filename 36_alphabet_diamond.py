"""
Pattern 36: Alphabet Diamond
Idea: Alphabet pyramid on top and its mirror at the bottom.

Sample output (n = 5):
    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
 ABCDCBA
  ABCBA
   ABA
    A
"""

n = int(input("Enter n (size of pattern): "))

def row(i):
    up = ''.join(chr(65 + j) for j in range(i))
    return ' ' * (n - i) + up + up[-2::-1]

for i in range(1, n + 1):
    print(row(i))
for i in range(n - 1, 0, -1):
    print(row(i))
