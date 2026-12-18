"""
Pattern 40: Concentric Number Square
Idea: Value = distance from the centre (largest of row/col distance) + 1.

Sample output (n = 5):
5 5 5 5 5 5 5 5 5
5 4 4 4 4 4 4 4 5
5 4 3 3 3 3 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 2 1 2 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 3 3 3 3 4 5
5 4 4 4 4 4 4 4 5
5 5 5 5 5 5 5 5 5
"""

n = int(input("Enter n (size of pattern): "))

size = 2 * n - 1
c = n - 1
for i in range(size):
    print(*[max(abs(i - c), abs(j - c)) + 1 for j in range(size)])
