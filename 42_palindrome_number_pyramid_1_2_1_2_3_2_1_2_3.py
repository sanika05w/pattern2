"""
Pattern 42: Palindrome Number Pyramid (1 / 2 1 2 / 3 2 1 2 3)
Idea: Count down from i to 1, then count up from 2 to i.

Sample output (n = 5):
        1
      2 1 2
    3 2 1 2 3
  4 3 2 1 2 3 4
5 4 3 2 1 2 3 4 5
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    nums = list(range(i, 0, -1)) + list(range(2, i + 1))
    print('  ' * (n - i) + ' '.join(map(str, nums)))
