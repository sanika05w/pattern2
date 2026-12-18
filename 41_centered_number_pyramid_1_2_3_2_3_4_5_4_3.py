"""
Pattern 41: Centered Number Pyramid (1 / 2 3 2 / 3 4 5 4 3)
Idea: Row i goes up from i to 2i-1 and comes back down to i.

Sample output (n = 5):
        1
      2 3 2
    3 4 5 4 3
  4 5 6 7 6 5 4
5 6 7 8 9 8 7 6 5
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    up = list(range(i, 2 * i))
    down = list(range(2 * i - 2, i - 1, -1))
    print('  ' * (n - i) + ' '.join(map(str, up + down)))
