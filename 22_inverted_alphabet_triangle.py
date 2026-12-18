"""
Pattern 22: Inverted Alphabet Triangle
Idea: Row i (going down from n) prints the first i letters.

Sample output (n = 5):
A B C D E
A B C D
A B C
A B
A
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n, 0, -1):
    print(*[chr(65 + j) for j in range(i)])
