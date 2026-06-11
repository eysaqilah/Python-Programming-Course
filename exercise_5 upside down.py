# This function prints the first n rows of Pascal’s triangle, but with
# each entry converted to a letter of the alphabet.  The conversion is:
#
#       1 → A, 2 → B, 3 → C, …, 26 → Z, 27 → A, 28 → B, ...
##
# Each row is printed on its own line, visually centered.
# The letters in a row are separated by single spaces.
#
# In the printed output, no line has any trailing space.
#
# You can assume that the argument to letter_pascal() is an integer
# at least equal to 1.
#
# Reminder: In Pascal’s triangle, any entry that is not on the boundary
# (i.e., not a 1 at the left or right edge) is equal to the sum of the two
# entries directly above it: the one above-left and the one above-right.
# This rule generates all the interior values of the triangle.
#
# The output is printed out, not returned.


from string import ascii_uppercase


def letter_pascal(n):
    '''
    >>> letter_pascal(1)
    A
    >>> letter_pascal(2)
     A
    A A
    >>> letter_pascal(3)
      A
     A A
    A B A
    >>> letter_pascal(4)
       A
      A A
     A B A
    A C C A
    >>> letter_pascal(6)
         A
        A A
       A B A
      A C C A
     A D F D A
    A E J J E A
    '''
    str_abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # REPLACE THE PASS STATEMENT ABOVE WITH YOUR CODE
    row = [1]
    rows = []
    for h in range(n):

        y = " ".join(str_abc[(x-1)%26] for x in row)
        line=" "*(n-1-h)+y
        # print(line)
        rows.append(line)

        new_row = [1]
        
        for x in range(len(row)-1):
            adding = row[x]+row[x+1]
            new_row.append(adding)
        new_row.append(1)
        row = new_row
    for down_row in reversed(rows):
        print(down_row)
        

# 2
# 1
# 0
letter_pascal(3)
letter_pascal(10)


# if __name__ == '__main__':
#     import doctest
#     doctest.testmod()
