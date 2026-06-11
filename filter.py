data = [666,1,2,3,22,44,55]

length_2 = filter(lambda x: len(str(x))==2, data)
leng = list(length_2)

print(leng)

numbers = [1, 2, 3, 4, 5, 6]
evens = filter(lambda x: x % 2 == 0, numbers)
print(list(evens))  # Output: [2, 4, 6]

# filter(function, iterable)f
# function: A function or lambda that tests each element.
# If set to None, it removes all falsy values like 0, None, and empty 
# strings.iterable: The sequence to be filtered (e.g., list, set, or dictionary).
ages = (5, 12, 17, 18, 24, 32)

def myFunc(x):
  if x < 18:
    return False
  else:
    return True

adults = filter(myFunc, ages)
print(type(adults))
for x in adults:
  print(x)