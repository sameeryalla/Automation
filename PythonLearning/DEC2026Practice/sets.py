#this file is about sets in python
favrtgames = {"The Witcher 3", "Cyberpunk 2077", "Elden Ring", "God of War", "Horizon Zero Dawn"}
print(type(favrtgames).__name__)#Set
print(favrtgames)
print("The Witcher 3" in favrtgames)#True
for game in favrtgames:
    print(game)
favrtgames.add("Red Dead Redemption 2")
for game in favrtgames:
    print(game)

#Create a set called unique that holds all the unique numbers from the list called numbers.
numbers = [3, 2, 2, 4, 5, 5, 2, 4, 9, 3, 10, 10, 1, 5, 2, 10, 1, 9, 2]
unique = set(numbers)
print(unique)

unique2=set()
for num in numbers:
    unique2.add(num)
print(unique2)
