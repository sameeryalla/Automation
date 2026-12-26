#tuple is list that cannot be changed
favrtgames=("Cricket", "Badminton", "Football", "Hockey")
print(type(favrtgames))
print(favrtgames)
print(favrtgames[0])
print(favrtgames[1])
print(favrtgames[2])

#favrtgames.insert(1,"Chess") #tuples are immutable so we cannot add or remove elements from tuple

for game in favrtgames:
    print(game)
for index in range(len(favrtgames)):
    print(favrtgames[index])


#combine two tuples
tuple1=("Cricket", "Badminton", "Football", "Hockey")
tuple2=("Tennis", "Chess", "Volleyball")
tuple3=tuple1+tuple2
print(tuple3)