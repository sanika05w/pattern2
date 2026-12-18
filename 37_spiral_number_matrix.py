"""
Pattern 37: Spiral Number Matrix
Idea: Fill the border, then shrink the boundaries (top, bottom, left, right) and repeat.

Sample output (n = 5):
  1   2   3   4   5
 16  17  18  19   6
 15  24  25  20   7
 14  23  22  21   8
 13  12  11  10   9
"""

n = int(input("Enter n (size of pattern): "))

m = [[0] * n for _ in range(n)]
top, bottom, left, right = 0, n - 1, 0, n - 1
num = 1
while top <= bottom and left <= right:
    for j in range(left, right + 1):
        m[top][j] = num
        num += 1
    top += 1
    for i in range(top, bottom + 1):
        m[i][right] = num
        num += 1
    right -= 1
    if top <= bottom:
        for j in range(right, left - 1, -1):
            m[bottom][j] = num
            num += 1
        bottom -= 1
    if left <= right:
        for i in range(bottom, top - 1, -1):
            m[i][left] = num
            num += 1
        left += 1
for row in m:
    print(*[str(x).rjust(3) for x in row])
