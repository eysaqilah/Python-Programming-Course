# COMP9021 25T2 - Rachid Hamadi
# Sample Exam Question 8


'''
Will be tested with letters, a string of DISTINCT UPPERCASE letters only.
You might find permutations() function from itertools module useful.
'''

from itertools import permutations
from collections import Counter

def f(letters):
    '''
    >>> f('ABCDEFGH')
    There is no solution
    >>> f('GRIHWSNYP')
    The pairs of words using all (distinct) letters in "GRIHWSNYP" are:
    ('SPRING', 'WHY')
    >>> f('ONESIX')
    The pairs of words using all (distinct) letters in "ONESIX" are:
    ('ION', 'SEX')
    ('ONE', 'SIX')
    >>> f('UTAROFSMN')
    The pairs of words using all (distinct) letters in "UTAROFSMN" are:
    ('AFT', 'MOURNS')
    ('ANT', 'FORUMS')
    ('ANTS', 'FORUM')
    ('ARM', 'FOUNTS')
    ('ARMS', 'FOUNT')
    ('AUNT', 'FORMS')
    ('AUNTS', 'FORM')
    ('AUNTS', 'FROM')
    ('FAN', 'TUMORS')
    ('FANS', 'TUMOR')
    ('FAR', 'MOUNTS')
    ('FARM', 'SNOUT')
    ('FARMS', 'UNTO')
    ('FAST', 'MOURN')
    ('FAT', 'MOURNS')
    ('FATS', 'MOURN')
    ('FAUN', 'STORM')
    ('FAUN', 'STROM')
    ('FAUST', 'MORN')
    ('FAUST', 'NORM')
    ('FOAM', 'TURNS')
    ('FOAMS', 'RUNT')
    ('FOAMS', 'TURN')
    ('FORMAT', 'SUN')
    ('FORUM', 'STAN')
    ('FORUMS', 'NAT')
    ('FORUMS', 'TAN')
    ('FOUNT', 'MARS')
    ('FOUNT', 'RAMS')
    ('FOUNTS', 'RAM')
    ('FUR', 'MATSON')
    ('MASON', 'TURF')
    ('MOANS', 'TURF')
    '''
    with open('dictionary.txt') as f:
        data =[]
        for line in f:
            data.append(line.strip())
    target= Counter(letters)
    possible_word = []
    for word in data:
        counter_word = Counter(word)

        if counter_word <= target:
            possible_word.append(word)
    # print(possible_word)

    list_of_tuple = []
    for i in range(len(possible_word)):
        for j in range(i+1,len(possible_word)):
            word_1 = Counter(possible_word[i])
            word_2 = Counter(possible_word[j])
            if word_1 + word_2 == target:
                # print(possible_word[i], possible_word[j])
                list_of_tuple.append((possible_word[i],(possible_word[j])))
    # print(list_of_tuple)
    
    if list_of_tuple:
        print(f'The pairs of words using all (distinct) letters in "{letters}" are:')
        for a,b in list_of_tuple:
            print((a,b))
    else:
        print("There is no solution")
            # if possible_word[i]+possible_word[j] == target:
        
if __name__ == '__main__':
    import doctest
    doctest.testmod()
