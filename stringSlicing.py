names = "Ankita,Shuvam"
print(names[0:6]) #0 to n-1
print(len(names))
fruit = "Mango"
mangoLen = len(fruit)
print(mangoLen)
print(fruit[0:4]) #Including 0 but not 4
print(fruit[1:4]) #Including 1 but not 4
print(fruit[:4])
print(fruit[:])
print(fruit[:5])
print(fruit[0:-3]) #Negative slicing
print(fruit[:len(fruit)-3]) # same as above
print(fruit[-3:len(fruit)-1]) #2:4
