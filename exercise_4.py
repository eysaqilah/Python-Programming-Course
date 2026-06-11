# This function returns all strictly alternating-parity sublists of the
# list L passed as argument.  A sublist alternates in parity if its
# elements go:
#
#       even, odd, even, odd, ...
#   or  odd, even, odd, even, ...
#
# Single-element sublists alternate trivially.
#
# Sublists with identical values may occur more than once if they come
# from different positions in L.
#
# The sublists are returned in the order naturally determined by this
# process: all sublists starting at index 0 (in the order in which they
# are extended to the right), then all sublists starting at index 1, and
# so on.
#
# You can assume that the argument to alternating_parity_sublists() is a
# list of integers.
#
# The output is returned, not printed.


def alternating_parity_sublists(L):
    '''
    >>> alternating_parity_sublists([])
    []
    >>> alternating_parity_sublists([7])
    [[7]]
    >>> alternating_parity_sublists([2, 3])
    [[2], [2, 3], [3]]
    >>> alternating_parity_sublists([1, 4, 7])
    [[1], [1, 4], [1, 4, 7], [4], [4, 7], [7]]
    >>> alternating_parity_sublists([2, 2, 3])
    [[2], [2, 3], [2], [2, 3], [3]]
    >>> alternating_parity_sublists([3, 8, 5])
    [[3], [3, 8], [3, 8, 5], [8], [8, 5], [5]]
    >>> alternating_parity_sublists([1, 2, 2, 3])
    [[1], [1, 2], [1, 2, 3], [1, 2], [1, 2, 3], [2], [2, 3], [2], [2, 3], [3]]
    >>> alternating_parity_sublists([2, 3, 4, 5])
    [[2], [2, 3], [2, 3, 4], [2, 3, 4, 5], [2, 5], [3], [3, 4], [3, 4, 5], [4], [4, 5], [5]]
    >>> alternating_parity_sublists([2, 2, 2, 3, 3])
    [[2], [2, 3], [2, 3], [2], [2, 3], [2, 3], [2], [2, 3], [2, 3], [3], [3]]
    '''
    result = []

    def extend(current, last_index):
        result.append(current)

        last_value = current[-1]

        for next_index in range(last_index + 1, len(L)):
            if L[next_index] % 2 != last_value % 2:
                extend(current + [L[next_index]], next_index)

    for start_index in range(len(L)):
        extend([L[start_index]], start_index)

    return result
    
    # REPLACE THE RETURN STATEMENT ABOVE WITH YOUR CODE


if __name__ == '__main__':
    import doctest
    doctest.testmod()
