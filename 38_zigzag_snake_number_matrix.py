"""
Pattern 38: Zigzag (Snake) Number Matrix
Idea: Fill each row with numbers. Reverse every odd row.

Sample output (n = 5):
  1   2   3   4   5
 10   9   8   7   6
 11  12  13  14  15
 20  19  18  17  16
 21  22  23  24  25
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    nums = list(range(i * n + 1, i * n + n + 1))
    if i % 2 == 1:
        nums.reverse()
    print(*[str(x).rjust(3) for x in nums])
