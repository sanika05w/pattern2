"""
Pattern 35: Number Diamond (each row repeats its number)
Idea: Pyramid of the row number, then the mirrored lower half.


Sample output (n = 5):
    1
   2 2
  3 3 3
 4 4 4 4
5 5 5 5 5
 4 4 4 4
  3 3 3
   2 2
    1
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(' ' * (n - i) + (str(i) + ' ') * i)
for i in range(n - 1, 0, -1):
    print(' ' * (n - i) + (str(i) + ' ') * i)
