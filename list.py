l = [3,5,6]
print(l)
print(type(l))

marks = [3,5,6,"Ankita",True]
print(marks)
print(marks[:])
print(marks[1:])
print(marks[1:len(marks)])
print(marks[0:len(marks)])
print(marks[:7])
print(marks[1:-1]) #Negative indexing
print(marks[1:4]) #Positive indexing ; slicing is done a sin strings
print(marks[1:4:2]) # 2 is in jump index
print(marks[1:4:3])
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(marks[-3]) #Negative Indexing
print(marks[len(marks)-3]) #Positive Indexing
print(marks[5-3])
print(marks[2])
# We can add items in a list using append method, so list can ne changed

if 7 in marks:
    print("Yes")
else:
    print("No")

if "Ankita" in marks:
    print("Yes")
else:
    print("No")

if "6" in marks:
    print("Yes")
else:
    print("No")

if "arry" in "Harry":
    print("Yes")
else:
    print("No")

if "ary" in "Harry":
    print("Yes")
else:
    print("No")

if "Ha" in "Harry":
    print("Yes")
else:
    print("No")

#Same thing is applies for string as well

#List Comprehension
lst = [i*i for i in range (4)]
print(lst)

lst = [i*i for i in range (10) if i%2 == 0]
print(lst)