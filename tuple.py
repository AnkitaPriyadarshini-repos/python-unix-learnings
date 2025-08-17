tup = (1,5,6,)
print(type(tup),tup) #Tuple cannot be changed
# tup[0] = 90 # will show error
tup = [1,5,6] # here tup is a list so we can modify and the list name is tup here
tup[0] = 90
print(type(tup),tup)

tup = (1)
print(type(tup),tup)
# If you are creating a tuple with only one element so you have to add a comma (,) at the last to avoid confusion for python
tup = (1,)
print(type(tup),tup)
 
# Tuple is used to create a constant list which you don't want to change even by mistake
tup = (1,5,6,"green",True)
print(type(tup),tup)
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])
print(tup[-1])
print(tup[5-1])
print(tup[4])
if 6 in tup:
    print("Yes 6 is present in the tuple.")
#Slicing 
tup2 = tup[1:4]
print(tup2)
tup2 = tup[:]
print(tup2)
tup2 = tup[:4]
print(tup2)
tup2 = tup[0:]
print(tup2)