"""
A Third Silly Script
Calculates Values for Stirling Numbers of the Second Kind, a recursive function
used for counting that follows the formula:
S(m, n) = S(m-1, n-1) +(n * S(m-1, n))

Also will calculate the number of possible onto or 1to1 functions given a permutation

It's a little broken

Author: Korben Reehill
Date: 4/10/2024
"""
import math as ma

corq:str = "C"
ctype:str = "S"

def s(m:int, n:int):
    if m < n:
        return 0
    elif m == n or m == 1:
        return 1
    else:
        return (s(m-1, n-1) + (n * (s(m-1, n))))

def main():
    while True:
        corq = input("(C)alculate or (Q)uit: ")
        if corq.lower() != "c" and corq.lower() != "calculate":
            print("Goodbye!")
            return 0
        ctype:str = str(input("(S)terling, (1)to1, or (O)nto: "))
        m:int = int(input("Enter your 'm' value: "))
        n:int = int(input("Enter your 'n' value: "))
        if ctype.lower() == "s" and ctype.lower() == "sterling":
            print(s(m, n))
        elif ctype.lower() == "1" and ctype.lower() == "1to1"  and ctype.lower() == "onetoone":
            print(ma.factorial(m) * (ma.comb(m, n)))
        else:
            print(ma.factorial(n) * (s(m, n)))
        

if __name__ == "__main__":
    main()