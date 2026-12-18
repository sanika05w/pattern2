"""
Pattern 50: Heart
Idea: Fixed 6 x 7 grid. Four small conditions decide where the stars go.


Sample output (n = 5):
 ** **
*  *  *
*     *
 *   *
  * *
   *
"""

for row in range(6):
    line = ''
    for col in range(7):
        if (row == 0 and col % 3 != 0) or (row == 1 and col % 3 == 0) \
           or (row - col == 2) or (row + col == 8):
            line += '*'
        else:
            line += ' '
    print(line)
