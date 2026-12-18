"""
Pattern 15: Floyd's Triangle
Idea: Keep one counter that never resets. Print and increase it.

Sample output (n = 5):
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15
"""


n = int(input("Enter n (size of pattern): "))

num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=' ')
        num += 1
    print()
