name='Sameer Yalla'
bool=True
if bool:
    print("Hello", name)
else:
    print("Goodbye", name)

a=int(input("Enter a number:"))
b=int(input("Enter another number:"))
c=int(input("Enter a third number:"))
if a>b and a>c:
    print("a is the largest number")
    if(b>c):
        print("b is the second largest number")
elif b>a and b>c:
    print("b is the largest number")
    if a>c:
        print("a is the second largest number")
    else:
        print("c is the second largest number")
else:
    print("c is the largest number")
    if a>b:
        print("a is the second largest number") 
    else:
        print("b is the second largest number")

random_number = int(input("Enter a random number: "))
if random_number%2==0:
    print(f"{random_number} is an even number.")
else:
    print(f"{random_number} is an odd number.")

#finding sequence of prime numbers between 1 and 100
seq=int(input("Enter the upper limit for prime numbers: "))
for num in range(1, seq + 1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)