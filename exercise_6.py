# This function generates a list of digit-rotations of an input integer.
#
# Depending on the sign of the input, the rotations are produced in
# one of two directions:
#
#   • If the input is POSITIVE, the digits are rotated to the RIGHT.
#
#   • If the input is NEGATIVE, the digits are rotated to the LEFT.
#
# The sign of the input number is preserved in all rotations.
#
# You can assume that the argument to rotations() is an integer in which
# no digit 0 occurs.
#
# The output is returned, not printed.


def rotations(n):
    '''
    >>> rotations(1)
    [1]
    >>> rotations(-12)
    [-12, -21]
    >>> rotations(123)
    [123, 312, 231]
    >>> rotations(-1234)
    [-1234, -2341, -3412, -4123]
    >>> rotations(5555)
    [5555, 5555, 5555, 5555]
    >>> rotations(6789)
    [6789, 9678, 8967, 7896]
    >>> rotations(-782948)
    [-782948, -829487, -294878, -948782, -487829, -878294]
    '''
    sign = -1 if n < 0 else 1
    number = str(abs(n))
    row = []
    if n > 0:
        for i in range(len(number)):
            rotated = number[-i:]+number[:-i]
            row.append(sign*int(rotated))
        return row
    else:
        for i in range(len(number)):
            indexes = list(range(i, len(number)))+list(range(i))
            rotated = ""
            for j in indexes:
                rotated+=number[j]
            row.append(sign*int(rotated))
        return row
    # REPLACE THE RETURN STATEMENT ABOVE WITH YOUR CODE
# rotations(123)
# # [123, 312, 231]
# # 012..201..120
# rotations(-1234)
# [-1234, -2341, -3412, -4123]
# 0123..1230...2301
if __name__ == '__main__':
    import doctest
    doctest.testmod()
