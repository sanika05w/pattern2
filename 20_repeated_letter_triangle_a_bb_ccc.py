"""
Pattern 20: Repeated Letter Triangle (A BB CCC)
Idea: Row i prints the i-th letter, i times.

Sample output (n = 5):
A
B B
C C C
D D D D
E E E E E
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*[chr(64 + i)] * i)
