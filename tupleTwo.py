# Manipulating tuples -> If you want to add,remove,chnage tuple items then first you must convert the tuple to a list
# And then you can perform the function like adding,removing,changing and then again you can convert the list to tuple
countries = ("Spain","Italy","India","England","Germany")
temp = list(countries)
temp.append("Russia")
temp.pop(3)
temp[2] = "Finland"
countries = tuple(temp)
print(countries)

# We can concatenate two tuples to create a new tuple directly
countries = ("Pakistan","Afganistan","Bangladesh","Shrilanka")
countries2 = ("Vietnam","India","China")
SouthEastAsia = countries + countries2
print(SouthEastAsia)

tuple1 = (0,1,2,3,2,3,1,3,2)
res = tuple1.count(3)
print('count of 3 in tuple1 is:',res)

# index() method is same as List.index -> it returns the first occurence of the given element from Tuple
# this methods raises error if the value is not present in the Tuple
tuple1 = (0,1,2,3,2,31,1,3,2)
res = tuple1.index(31)
print('index of 31 in tuple1 is:',res)

tuple1 = (0,1,2,3,2,31,1,3,2,3)
res = tuple1.index(3,4,8)
print('index of 3 in tuple1 is:',res)

tuple1 = (0,1,2,3,2,3,1,3,2)
res = len(tuple1)
print('Length of tuple1 is:',res)