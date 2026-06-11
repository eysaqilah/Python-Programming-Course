# ord(c) returns the encoding of character c.
# chr(e) returns the character encoded by e.


def rectangle(width, height):
    '''
    Displays a rectangle by outputting lowercase letters, starting with a,
    in a "snakelike" manner, from left to right, then from right to left,
    then from left to right, then from right to left, wrapping around when z is reached.
    
    >>> rectangle(1, 1)
    a
    >>> rectangle(2, 3)
    ab
    dc
    ef
    >>> rectangle(3, 2)
    abc
    fed
    >>> rectangle(17, 4)
    abcdefghijklmnopq
    hgfedcbazyxwvutsr
    ijklmnopqrstuvwxy
    ponmlkjihgfedcbaz
    '''
    # print()
    # REPLACE THE PREVIOUS LINE WITH YOUR CODE
    # string_abc = "abcdefghijklmnopqrstuvwxyz"
    # count = 0
    # # list_abc = []
    # for h in range(height):
    #     line = []
    #     for w in range(width):
    #         line.append(string_abc[(count%26)])
    #         count += 1
            
    #     if h%2==1:
    #         line.reverse()
    #     # print(line)
    #     print("".join(line))

    string='abcdefghijklmnopqrstuvwxyz'
    count = 0
    for h in range(height):
        line = []
        for w in range(width):
            line.append(str(string[count%26]))
            count +=1
        if h %2==1:
            line.reverse()
        print("".join(line))
# if __name__ == '__main__':
#     import doctest
#     doctest.testmod()
rectangle(2, 3)
rectangle(17, 4)