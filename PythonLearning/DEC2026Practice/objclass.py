class Dog:
    print("Dog build")
    '''
    def __init__(self):
        print("called from init")
    '''
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
        print("called from init")
    dogInfo="Dogs are animals with 4 legs and a tail"
    def BarkHello():
        print("Bark hello when I say bark1")
        return "Bark hello when I say bark2"
    def BarkHello2(self):
            print("Bark hello when I say bark1")
            return "Bark hello when I say bark2"
        
dog1=Dog("Raja",10,"Male")
#dog1.name="Raja"
dog2=Dog("rani",11,"Female")
#dog2.name="Rani"
dog2.dogInfo="Change the description"
print(dog1.name)
print(dog2.name)
print(dog1.dogInfo)
print(dog2.dogInfo)
dog3=Dog("puppy",8,"Male")
print(dog3.name)
print(dog3.age)
print(dog3.gender)
Dog.BarkHello()
print(dog1.BarkHello2())