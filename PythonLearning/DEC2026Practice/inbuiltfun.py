#Use the Filter() function to exclude items in an iterable object (lists, tuples,dictionaries, etc)
ages = [5, 12, 17, 18, 24, 32]

def myFunc(x):
  if x < 18:
    return False
  else:
    return True

adults = filter(myFunc, ages)
print(type(adults))

for x in adults:
  print(x)