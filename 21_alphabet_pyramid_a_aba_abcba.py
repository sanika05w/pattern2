"""
Pattern 21: Alphabet Pyramid (A ABA ABCBA)
Idea: Go up in letters, then come back down without repeating the top letter.

Sample output (n = 5):
    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    up = ''.join(chr(65 + j) for j in range(i))
    print(' ' * (n - i) + up + up[-2::-1])
