name = "Ankita"
friend = "shuvam"
anotherFriend = 'Gudu'
print("Hello, " + name)
apple = 'He said, "I want to eat an apple"'#apple = "He said, "I want to eat an apple""-> wrong syntax -> we cannot have double quotes inside double quotes
print(apple)
#Now see multi-line string
orange = '''Hey
I am a fruit
juicy and tasty
round shaped'''
print(orange)
#Iterating over name
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
#print(name[5]) ->Throws an Index error
#Using for loop for orange
#Loop prints the string one by one
print("Lets use a for loop \n")
for character in orange:
    print(character)