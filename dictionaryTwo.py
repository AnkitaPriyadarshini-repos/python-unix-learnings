ep1 = {122:45, 123:89, 567:69, 670:69} #Senior
ep2 = {222:67, 566:90} #Junior
ep1.update(ep2)
print(ep1)

# Set-> unordered, dictionary-> ordered

ep1 = {122:45, 123:89, 567:69, 670:69} 
ep2 = {222:67, 566:90} 
ep1.clear()
print(ep1)

# How to create an empty dictionary
empt = {}
print(empt)

# pop method removes last key value pair
ep1 = {122:45, 123:89, 567:69, 670:69} 
ep2 = {222:67, 566:90} 
ep1.pop(122)
print(ep1)

ep1 = {122:45, 123:89, 567:69, 670:69} 
ep2 = {222:67, 566:90} 
ep1.popitem() # Last key value pair will be removed from the dictionary
print(ep1)

ep1 = {122:45, 123:89, 567:69, 670:69} 
ep2 = {222:67, 566:90} 
del ep1 # If now we print the ep1 then it will give us error

ep1 = {122:45, 123:89, 567:69, 670:69} 
ep2 = {222:67, 566:90} 
del ep1[122]
print(ep1)

