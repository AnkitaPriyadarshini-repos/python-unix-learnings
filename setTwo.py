s1 = {1,2,5,6}
s2 = {3,6,7}
print(s1.union(s2)) # We will get the combination of s1 and s2
s1.update(s2) # s1 ke andar woh values leh aao jo ki s2 ke andar hain
print(s1,s2) # Here s1 and s2 values remain untouched

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
cities3 = cities.union(cities2)
print(cities3)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
cities3 = cities.intersection(cities2)
print(cities3)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
cities.intersection_update(cities2)
print(cities)

# Symmetric Difference -> prints those values which are not common
cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
cities3 = cities.symmetric_difference(cities2)
print(cities3) # Order doesn't matter here

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
cities3 = cities.difference(cities2) #Refer it as a-b
print(cities3)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Tokyo","Seoul","Kabul","Madrid"}
print(cities.isdisjoint(cities2)) # It means no common elements

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities2 = {"Seoul","Kabul"}
print(cities.issuperset(cities2))
cities3 = {"Seoul","Madrid","Kabul"}
print(cities.issuperset(cities3))
print(cities3.issubset(cities))

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities.add("Helsinki")
print(cities)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities.remove("Tokyo") #remove() -> raises an error, discard() -> doesn't raises an error
print(cities)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities.discard("Tokyo2") 
print(cities)

cities = {"Tokyo","Madrid","Berlin","Delhi"}
item = cities.pop() # A random value will be popped and we can access the popped value too
print(cities)
print(item) 

cities = {"Tokyo","Madrid","Berlin","Delhi"}
del cities # To delete the entire set

# What if we don't want to delete the entire set, we just want to delete all items within that set
cities = {"Tokyo","Madrid","Berlin","Delhi"}
cities.clear()
print(cities)

info = {"Carla",19,False,5.9}
if "Carla" in  info:
    print("Carla ia present.")
else:
    print("Carla is absent.")