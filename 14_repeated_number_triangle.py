"""
Pattern 14: Repeated Number Triangle
Idea: Row i prints the number i, i times.

Sample output (n = 5):
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*([i] * i))
