"""
Pattern 48: Ending-Letter Triangle (E / DE / CDE)
Idea: Each row ends at the last letter and starts one letter earlier each time.


Sample output (n = 5):
E
D E
C D E
B C D E
A B C D E
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print(*[chr(65 + j) for j in range(n - i, n)])
