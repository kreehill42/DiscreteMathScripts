"""
File: ack.py
Author: Korben Reehill
Date: 3/4/2024

Given two inputs, calculates the result using the inductive version of the
Ackermann function
"""

corq:str = 'C'
m:int
n:int

def ack(m: int, n: int) -> int:
    if m  == 0:
        return 2 * n
    elif m >= 1 and n == 0:
        return 0
    elif m >= 1 and n == 1:
        return 2
    else:
        return ack(m-1, ack(m, n-1))

def main():
    while True:
        corq:str = input('(C)alculate or (Q)uit?: ')
        if corq == 'Q' or corq == 'q' or corq == 'Quit' or corq == 'quit':
            print('Goodbye!')
            return 0
        m = int(input('Enter your "m" integer: '))
        n = int(input('Enter your "n" integer: '))
        print(ack(m, n))

if __name__ == "__main__":
    main()