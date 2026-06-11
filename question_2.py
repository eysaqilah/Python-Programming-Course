# COMP9021 25T2 - Rachid Hamadi
# Sample Exam Question 2


'''
You might find the function bin() useful.
Will be tested with n a strictly positive integer.
'''

import sys


def f(n):
    '''
    >>> f(1)
    1 in binary reads as: 1.
    Only one bit is set to 1 in the binary representation of 1.
    >>> f(2)
    2 in binary reads as: 10.
    Only one bit is set to 1 in the binary representation of 2.
    >>> f(3)
    3 in binary reads as: 11.
    2 bits are set to 1 in the binary representation of 3.
    >>> f(7)
    7 in binary reads as: 111.
    3 bits are set to 1 in the binary representation of 7.
    >>> f(2314)
    2314 in binary reads as: 100100001010.
    4 bits are set to 1 in the binary representation of 2314.
    >>> f(9871)
    9871 in binary reads as: 10011010001111.
    8 bits are set to 1 in the binary representation of 9871.
    '''
    # Insert your code here
    
    binary = bin(n)[2:]
    # print(binary)
    count =0
    for x in binary:
        if x == '1':
            count +=1
    print(f"{str(n)} in binary reads as: {str(binary)}.")
    if count > 1:
        print(f"{count} bits are set to 1 in the binary representation of {str(n)}.")
    else: 
        print(f"Only one bit is set to 1 in the binary representation of {str(n)}.")
    

if __name__ == '__main__':
    import doctest
    doctest.testmod()
