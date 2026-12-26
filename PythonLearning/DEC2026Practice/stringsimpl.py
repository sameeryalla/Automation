husName='Sameer Yalla'
wifeName="Swarupa Yalla"
age=40
#print above value using string concatenation and type conversion functions
print("Husband Name:", husName+"\nWife Name:", wifeName+"\nAge:", str(age))
'''
this is multiline comment
which allows you to write multiple lines of comments without using the # symbol for each line.  
to start a multiline comment, you can use triple quotes  
'''

mystory="he doesn't like to eat vegetables"
print(mystory)
mystory2='he doesn\'t like to eat vegetables, he doesn\'t like chicken also'
print(mystory2)

filepath1='c:\sameer\newfolder\text.txt'
print(filepath1)
filepath2='c:\\sameer\\newfolder\\text.txt'
print(filepath2)

print("\nHello"*5)

age=40
pi =3.14
print("my age is {} and pi is {}".format(age,pi))

print(husName.upper())
print(wifeName.lower())
filepath2 = filepath2.replace('.txt', '.csv')
print(filepath2)

#index. character and slicing
print(husName[0]) #first character
print(husName[-1]) #last character  
print(husName.upper()[-3]) #third character from last
print(husName[0:6]) #first 6 characters
print(husName[7:]) #from 7th character to 13th character
print(husName[:6]) #from 0th character to 5th character
print(husName[::2]) #every second character

#Print out the last 38 characters of the string lyric
lyric = """Can't stop, addicted to the shindig
Chop top, he says I'm gonna win big
Choose not a life of imitation
Distant cousin to the reservation
Defunct, the pistol that you pay for
This punk, the feeling that you stay for
In time, I want to be your best friend
Eastside love is living on the West End
Knock out, but boy you better come to
Don't die, you know the truth is some do
Go write your message on the pavement
Burn so bright, I wonder what the wave meant
White heat is screaming in the jungle
Complete the motion if you stumble
Go ask the dust for any answers
Come back strong with 50 belly dancers"""

print(lyric[-38:])