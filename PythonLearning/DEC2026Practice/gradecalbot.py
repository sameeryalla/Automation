pointspossible=100
studentname=input("Enter your name:")
score=float(input("Enter your score:"))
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