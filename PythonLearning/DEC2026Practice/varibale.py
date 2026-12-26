age=40
print(age)
pi=3.14
print(pi)
print('Type casting with Float '+str(float(age)))
#find are of a circle
PI=3.14
radius=5
area=PI*radius*radius
print('Area of Circle with radius '+str(radius)+' is '+str(area))

a=10
b=20
c=20.56
print('Sum of two integers: '+str(a+b))
print('Sum of integer and float: '+str(a+c))

#order of execution
x=10
y=20
z=-12.56
value1=x+z*y
value2=(x+z)*y
print('Value1: '+str(value1))
print('Value2: '+str(value2))

#square of a number
num=5
square=num**2
print('Square of '+str(num)+' is '+str(square))
print(47**1000)

#some math
num1=17
num2=5
print('Addition: '+str(num1+num2)) 
print('Subtraction: '+str(num1-num2))
print('Multiplication: '+str(num1*num2))   
print('Division: '+str(num1/num2))
print('Floor Division: '+str(num1//num2))
print('Modulus: '+str(num1%num2))
print('Exponentiation: '+str(num1**num2))
print('Exponentiation: '+str(pow(num1,num2)))
print('Square root: '+str(num1**0.5))
print('Square root: '+str(pow(num1,0.5)))
print('Cube root: '+str(num1**(1/3)))