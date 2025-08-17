# Set doesn't take repeated values
s = {2,4,2,6}
print(s)
# sets are unordered,unchangeable and do not store duplicate elements
info = {"Carla",19,False,5.9,19}
print(info) #Python doesn't gurantee to maintain the order in case of set

Ankita = {}
print(type(Ankita)) # Empty dictionary bana , empty set nehi
# let's make empty set now
Ankita = set()
print(type(Ankita))

for value in info:
    print(value) # set doesn't maintain order
    