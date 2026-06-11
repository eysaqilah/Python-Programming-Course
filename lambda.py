#lambda arguments: expression

#python sort by letters
data = [(1, 'b'), (3, 'a'), (2, 'c')]
sorted_data = sorted(data, key=lambda x: x[1])
print(sorted_data)

#sort by number
data.sort(key=lambda x: x[0])
print(data)