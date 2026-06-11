# 2019T1 PRE FINAL exercise_8.py

dictionary_file = 'dictionary.txt'


def number_of_words_in_dictionary(word_1, word_2):
    '''
    "dictionary.txt" is stored in the working directory.

    >>> number_of_words_in_dictionary('company', 'company')
    Could not find company in dictionary.
    >>> number_of_words_in_dictionary('company', 'comparison')
    Could not find at least one of company and comparison in dictionary.
    >>> number_of_words_in_dictionary('COMPANY', 'comparison')
    Could not find at least one of COMPANY and comparison in dictionary.
    >>> number_of_words_in_dictionary('company', 'COMPARISON')
    Could not find at least one of company and COMPARISON in dictionary.
    >>> number_of_words_in_dictionary('COMPANY', 'COMPANY')
    COMPANY is in dictionary.
    >>> number_of_words_in_dictionary('COMPARISON', 'COMPARISON')
    COMPARISON is in dictionary.
    >>> number_of_words_in_dictionary('COMPANY', 'COMPARISON')
    Found 14 words between COMPANY and COMPARISON in dictionary.
    >>> number_of_words_in_dictionary('COMPARISON', 'COMPANY')
    Found 14 words between COMPARISON and COMPANY in dictionary.
    >>> number_of_words_in_dictionary('CONSCIOUS', 'CONSCIOUSLY')
    Found 2 words between CONSCIOUS and CONSCIOUSLY in dictionary.
    >>> number_of_words_in_dictionary('CONSCIOUS', 'CONSCIENTIOUS')
    Found 3 words between CONSCIOUS and CONSCIENTIOUS in dictionary.
    '''
    data = []
    with open(dictionary_file) as f:
        for line in f:
            data.append(line.strip())
    
    if word_1 == word_2:
        
        if word_1 not in data:
            print(f"Could not find {word_1} in dictionary.")
        else:
            print(f"{word_1} is in dictionary.")
    else:
        if word_1 not in data:
            print(f"Could not find at least one of {word_1} and {word_2} in dictionary.")
        elif word_2 not in data:
            print(f"Could not find at least one of {word_1} and {word_2} in dictionary.")
        else:
            a = data.index(word_1)
            b = data.index(word_2)
            # start = min(a,b)
            # end = max(a,b)
            # res = end-start
            # print(f"Found {res+1} words between {word_1} and {word_2} in dictionary.")

            if a > b:
                a, b = b, a

            res = b-a + 1
            print(f"Found {res} words between {word_1} and {word_2} in dictionary.")
        

if __name__ == '__main__':
    import doctest
    doctest.testmod()
