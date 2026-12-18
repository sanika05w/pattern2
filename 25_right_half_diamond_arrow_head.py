"""
Pattern 25: Right Half Diamond (Arrow Head)
Idea: Stars grow up to n, then shrink back.

Sample output (n = 5):
*
**
***
****
*****
****
***
**
*
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print('*' * i)
for i in range(n - 1, 0, -1):
    print('*' * i)
