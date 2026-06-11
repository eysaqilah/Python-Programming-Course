# COMP9021 25T2 - Rachid Hamadi
# Sample Exam 2 Question 2


def f(N):
    '''
    >>> f(20)
    Here are your banknotes:
    $20: 1
    >>> f(40)
    Here are your banknotes:
    $20: 2
    >>> f(42)
    Here are your banknotes:
    $2: 1
    $20: 2
    >>> f(43)
    Here are your banknotes:
    $1: 1
    $2: 1
    $20: 2
    >>> f(45)
    Here are your banknotes:
    $5: 1
    $20: 2
    >>> f(2537)
    Here are your banknotes:
    $2: 1
    $5: 1
    $10: 1
    $20: 1
    $100: 25
    '''
    banknotes = [100, 20, 10, 5, 2, 1]
    # my_dict = dict.fromkeys(banknotes,0)
    my_dict = {key:0 for key in banknotes}
    for note in banknotes:
        my_dict[note] = N // note
        N = N % note
    # print(my_dict)
    print("Here are your banknotes:")
    for key, value in reversed(my_dict.items()):
        if value >=1:
            print(f"${key}: {value}")

                  

if __name__ == '__main__':
    import doctest
    doctest.testmod()
