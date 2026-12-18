"""
Pattern 46: Sandglass Numbers

Idea: Numbers 1..k on each row, with k shrinking then growing.
Sample output (n = 5):
1 2 3 4 5
  1 2 3 4
    1 2 3
      1 2
        1
      1 2
    1 2 3
  1 2 3 4
1 2 3 4 5
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    print('  ' * i + ' '.join(str(j) for j in range(1, n - i + 1)))
for i in range(n - 2, -1, -1):
    print('  ' * i + ' '.join(str(j) for j in range(1, n - i + 1)))
