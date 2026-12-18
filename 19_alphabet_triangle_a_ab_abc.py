"""
Pattern 19: Alphabet Triangle (A AB ABC)
Idea: chr(65) is 'A'. Row i prints the first i letters.

Sample output (n = 5):
A
A B
A B C
A B C D
A B C D E
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*[chr(65 + j) for j in range(i)])
