import pwinput
stringWord=pwinput.pwinput(prompt="Player 1, enter the secret word: ", mask="*")
#stringWord=input("Enter a string to start game:")
word=list(stringWord.lower())
flush=word[:]
#print(word)
flag=len(word)
life=int(input("Player1, Enter life line count:  "))
matchword=["*"]*flag
while(flag>0 and life>0):
    guess=input("Player2,Enter Guess letter:")
    life-=1
    if(flush.__contains__(guess)):
        index=flush.index(guess)
        matchword[index]=guess
        flush[index]="done"
        flag-=1
        print(matchword)
    else:
        print(f"{guess} is wrong letter and you lost one life. Please find lifes left below")
       # print(flush)
    print("lifes left with user:",life)
if(flag==0 and matchword==word):
    print("completed match word:",matchword)
    print(f'you won with {life} left')
else:
    print("completed match word:",matchword)
    print("you lost due to run out of lifelines")