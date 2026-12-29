#dictionaries
dogsAge={"Rocky":80,
         "Raja":75,
         "Rani":67}
print(type(dogsAge))
print(dogsAge)


words = ["PoGo","Spange","Lie-Fi"]
definitions = ["Slang for Pokemon Go","To collect spare change, either from couches, passerbys on the street or any numerous other ways and means","When your phone or tablet indicates that you are connected to a wireless network, however you are still unable to load webpages or use any internet services with your device"] 
cooldictionary =dict(zip(words,definitions))
print(cooldictionary)

##adding in to dictionary
dogsAge["Puppy"]="70"
print(f"After adding one record final dict is {dogsAge}")

#remove from directory
del(dogsAge["Rocky"])
print(f"After deleting one record final dict is {dogsAge}")

print(dogsAge.keys())
for key in dogsAge.keys():
    print(dogsAge[key])
for value in dogsAge.values():
    print(value)
for item in dogsAge.items():
    print(item)

dabools=[False, True, False, False, True]
trueflag=0
falseflag=0
count=dict()
for value in dabools:
    if(value==True):
        trueflag+=1
    elif(value==False):
        falseflag+=1
count["True"]=trueflag
count["False"]=falseflag

print(count)
