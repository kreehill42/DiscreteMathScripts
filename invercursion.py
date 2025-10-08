"""
Inverse Recursion Script for Discrete Mathematics
Author: Korben Reehill
Date: 3/8/2024

Given the pattern on the homework, use recursion to calculate the value of a^-3
"""

a:int
b:int
c:int
corq:str = 'C'

def findNegthree(curr:int, less:int, lessless:int) -> int:

    return ((-5 * less) + (5 * lessless) - curr)/3

def main():
     while True:
        corq:str = input('(C)alculate or (Q)uit?: ')
        if corq == 'Q' or corq == 'q' or corq == 'Quit' or corq == 'quit':
            print('Goodbye!')
            return 0
        a = int(input('Enter your "a" integer: '))
        b = int(input('Enter your "b" integer: '))
        c = int(input('Enter your "c" integer: '))
        print(findNegthree(a, b, c))

if __name__ == "__main__":
    main()