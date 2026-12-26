#lists
favrtgames=["Cricket", "Badminton", "Football", "Hockey"]
print(favrtgames)
print(favrtgames[0])
print(favrtgames[1])
print(favrtgames[2])
#list iteration using fopr loop
for game in favrtgames:
    print(game)
#list iteration using for loop with index(RANGE) as even number
for index in range(len(favrtgames)):
    if(index%2==0):
        print(favrtgames[index])
##add and remove elements from list
favrtgames.append("Tennis")
favrtgames.remove("Hockey")

for index in range(len(favrtgames)):
    print(favrtgames[index])

#add item using index
favrtgames.insert(1,"Chess")
for index in range(len(favrtgames)):
    print(favrtgames[index])

#delete item using index and using index value
del favrtgames[1]
favrtgames[1]='volleyball'
for index in range(len(favrtgames)):
    print(favrtgames[index])

#find where valleyball is in the list and replce with badminton
index = favrtgames.index("volleyball")
favrtgames[index]='badminton'
for index in range(len(favrtgames)):
    print(favrtgames[index])

word=list("Apple".lower())
print(word)
