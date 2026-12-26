"""
"""
'''print hello world'''
def sayhello():
    print("Hello, World!")
sayhello()

'''calculate grade based on score for each student name'''
def calculate_grade(score,studentname):
    if score>=90:
        print(f"{studentname} got Grade with score {score}: A")
    elif score>=80:
        print(f"{studentname} got Grade with score {score}: B")
    elif score>=70:
        print(f"{studentname} got Grade with score {score}: C")
    elif score>=60:
        print(f"{studentname} got Grade with score {score}: D")
    else:
        print(f"{studentname} got Grade with score {score}: F")

studentname=input("Enter your name:")
score=float(input("Enter your score:"))
calculate_grade(score,studentname)
calculate_grade(85,"John Doe")
calculate_grade(studentname="Jane Smith",score=92)



print(type(4))
print(type(4).__name__)
print(type(3.14))
print(type(3.14).__name__)
print(type("Hello"))
print(type("Hello").__name__)




