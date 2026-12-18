"""
Pattern 9: Solid Square

Idea: n rows, each with n stars.
Sample output (n = 5):
* * * * *
* * * * *
* * * * *
* * * * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(n):
    print('* ' * n)
