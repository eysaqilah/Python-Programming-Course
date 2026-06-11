list_a = [1, 2, 3]
list_b = [4, 5, 6]

# map() creates an iterator. An iterator can only be used once.
adding = map(lambda x,y: x+y, list_a,list_b)
for x in adding:
    print(x)
y = list(adding)
print(y)
#function, iterator
list_a = [10, 200, 3]
length = map(len, map(str,list_a))
print(list(length))