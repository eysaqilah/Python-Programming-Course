# COMP9021 25T2 - Rachid Hamadi
# Sample Exam 2 Question 1


def remove_consecutive_duplicates(word):
    '''
    >>> remove_consecutive_duplicates('')
    ''
    >>> remove_consecutive_duplicates('a')
    'a'
    >>> remove_consecutive_duplicates('ab')
    'ab'
    >>> remove_consecutive_duplicates('aba')
    'aba'
    >>> remove_consecutive_duplicates('aaabbbbbaaa')
    'aba'
    >>> remove_consecutive_duplicates('abcaaabbbcccabc')
    'abcabcabc'
    >>> remove_consecutive_duplicates('aaabbbbbaaacaacdddd')
    'abacacd'
    '''
    # Insert your code here (the output is returned, not printed out)
 
    words = list(word)
    if not words:
        return ''
    if len(words) == 1:
        return word
    L = [words[0]]
    for i in range(1,len(words)):
        if words[i] == words[i-1]:
            continue
        L.append(words[i])
    return "".join(L)
remove_consecutive_duplicates('ab')
if __name__ == '__main__':
    import doctest
    doctest.testmod()
