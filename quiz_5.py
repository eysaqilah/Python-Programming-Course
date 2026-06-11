from pathlib import Path


# Written by *** for COMP9021

# Words in literary extracts are compared with a dictionary.
#
# You are given:
# - a file dictionary.txt containing one dictionary word per line;
# - a directory whose name is provided as an argument to the function;
# - that directory contains subdirectories only;
# - each subdirectory is named after an author;
# - each author directory contains one or more .txt files;
# - each such file is named after a work by that author;
# - each file contains a short extract from that work;
# - there are no deeper levels of subdirectories to explore.
#
# Write a function least_conformist_texts(directory_name) that:
# - reads all words from dictionary.txt;
# - scans all .txt files contained in the author subdirectories of directory_name;
# - extracts words from each file;
# - compares them with the dictionary;
# - computes, for each file:
#       total number of words
#       number of valid words
#       number of invalid words
#       nonconformity = invalid_words / total_words
# - prints the results grouped by author, in alphabetical order of authors;
# - for each author, prints works in alphabetical order of file name;
# - determines the least conformist work;
# - determines the least conformist author;
# - prints both.
#
# A word is defined as a sequence of letters only (A-Z or a-z),
# provided that it is delimited by separators.
#
# The only separators are:
# - space, newline, tab
# - the punctuation characters: . , ; : ! ? ( ) "
#
# Any token that contains a character other than a letter
# must be ignored entirely.
#
# In particular:
# - tokens containing an apostrophe (') are ignored;
# - tokens containing a hyphen (-) are ignored;
# - tokens containing a digit are ignored.
#
# This means for instance that:
# - "airport." contains the word airport
# - "Alice," contains the word Alice
# - "don't" is ignored
# - "well-known" is ignored
# - "X-37" is ignored
#
# The input files may contain apostrophes and hyphens.
# However, single quotes are not used as quotation marks;
# quoted text, when present, is always enclosed in double quotes.
#
# Comparisons with the dictionary are case-insensitive:
# words extracted from text files must be converted to uppercase
# before being looked up in the dictionary.
#
# If a file contains no words at all, then its nonconformity is defined to be 0.
#
# The least conformist work is the one with the highest nonconformity.
# If two works have the same nonconformity, then:
# - the one with more invalid words is considered less conformist;
# - if there is still a tie, then the alphabetically smaller path
#   author_name/file_name is chosen.
#
# The least conformist author is determined by combining all words
# from all that author's files:
# - total words for the author
# - total valid words for the author
# - total invalid words for the author
# - author nonconformity = total_invalid / total_words
#
# If two authors have the same nonconformity, then:
# - the one with more invalid words is considered less conformist;
# - if there is still a tie, then the alphabetically smaller author name
#   is chosen.
#
# The output must have the following form:
# AuthorName:
#   work_name.txt:
#     words: ...
#     valid: ...
#     invalid: ...
#     nonconformity: ...
#
# After all authors and works have been printed, the program must print:
# LEAST CONFORMIST WORK
#   AuthorName/work_name.txt
#   nonconformity: ...
#
# LEAST CONFORMIST AUTHOR
#   AuthorName
#   nonconformity: ...
#
# Nonconformity must always be printed with exactly two digits after
# the decimal point.
#
# Formatting requirements:
# - There must be no blank line between works of the same author.
# - There must be exactly one blank line between two authors.
# - There must be exactly one blank line before "LEAST CONFORMIST WORK".
# - There must be exactly one blank line before "LEAST CONFORMIST AUTHOR".
#
# Important:
# The function least_conformist_texts(directory_name) must use the
# directory name provided as argument to locate and process files.
# In particular:
# - absolute paths must NOT be used;
# - hard-coded directory names must NOT be used;
# - all file accesses must be performed relative to directory_name.
#
# Any submission that does not correctly use the provided directory_name
# argument will fail the tests.
#
# Submissions that fail due to incorrect handling of paths will NOT be
# reconsidered or reassessed.
#
# Example:
# least_conformist_texts('A literary hierarchy') prints:
# Carroll:
#   alice.txt:
#     words: 123
#     valid: 89
#     invalid: 34
#     nonconformity: 0.28
#   looking_glass.txt:
#     words: 100
#     valid: 80
#     invalid: 20
#     nonconformity: 0.20
# 
# Wilde:
#   dorian_gray.txt:
#     words: 97
#     valid: 75
#     invalid: 22
#     nonconformity: 0.23
#   happy_prince.txt:
#     words: 94
#     valid: 79
#     invalid: 15
#     nonconformity: 0.16
#   importance_of_being_earnest.txt:
#     words: 78
#     valid: 58
#     invalid: 20
#     nonconformity: 0.26
# 
# LEAST CONFORMIST WORK
#   Carroll/alice.txt
#   nonconformity: 0.28
# 
# LEAST CONFORMIST AUTHOR
#   Carroll
#   nonconformity: 0.24


from pathlib import Path

def contain_digit(word):
    for ch in word:
        if ch.isdigit(): 
            return True
    return False
    
def contain_hypens(word):
    for ch in word:
        if "'" in ch:
            return True
    return False
        
def analyze_file(filename, dictionary_path):
     with open(filename) as file1, \
          open(dictionary_path) as file2:
          text = file1.readlines()
          dictionary = file2.readlines()
          dic_clean= [x.strip() for x in dictionary]

     stack = []
     for line in text:
          for w in line.strip().split():
               if "-" in w:
                    continue
               if contain_digit(w):
                    continue
               if contain_hypens(w):
                    continue
               for punctuation in '.,;:!?()"':
                    w = w.replace(punctuation, "")
               stack.append(w.upper())
     valid= [item for item in stack if item in dic_clean]
     invalid = [item for item in stack if item not in dic_clean]
     invalid_count = len(invalid)
     if len(stack) == 0:
         nonconform = 0
     else:
        nonconform = len(invalid)/len(stack)
    #  print("    words:", len(stack))
    #  print("    valid:", len(valid))
    #  print("    invalid:", len(invalid))
    #  print(f"    nonconformity: {nonconform:.2f}")
     return nonconform,invalid_count 

def least_conformist_texts(directory_name):
    author = {}
    author_average = {}
    folder2 = Path(directory_name)
    dictionary_path = "dictionary.txt"
    subdirectories = [x for x in folder2.iterdir() if x.is_dir()]
    for subdir in sorted(subdirectories):
        print(subdir.name+":")
        nonconform_total = []
        for filename in sorted(subdir.glob('*.txt')):
            print(" "*2+filename.name+":")
            nonconform,invalid_count = analyze_file(filename, dictionary_path)
            idx = subdir.name +"/"+ filename.name
            nonconform_total.append(nonconform)
            author[idx] = [nonconform,invalid_count]
        print()
        idx2 = subdir.name
        average = sum(nonconform_total)/len(nonconform_total)
        author_average[idx2] = average
    least_work = min(author.items(), key = lambda item: (-item[1][0], -item[1][1], item[0]))
    work_name = least_work[0]
    work_nonconform = least_work[1][0]
    # print("LEAST CONFORMIST WORK")
    # print(" "*2 + work_name)
    # print(" "*2 + f"nonconformity: {work_nonconform:.2f}")
    
    # max_value2 = max(author_average.values())
    # for key, value in author_average.items():
    #     if value == max_value2:
    #         print()
    #         print("LEAST CONFORMIST AUTHOR")
    #         print(" "*2 + key)
    #         print(" "*2 + f"nonconformity: {value:.2f}")


# POSSIBLY DEFINE OTHER FUNCTIONS

least_conformist_texts('A literary hierarchy')
    # REPLACE THE PASS STATEMENT ABOVE WITH YOUR CODE

