#List Methods
l = [1,2,4,6]
print(l)
l.append(7) # 7 will be added at the end of the list
print(l)

l = [11,45,3,1,2]
print(l)
l.sort()
print(l) # l will be sorted in ascendimg order

l = [11,45,3,1,2]
print(l)
l.sort(reverse = True)
print(l) # l will be sorted in desending order

l = [11,45,3,1,2]
print(l)
l.reverse()
print(l) # jo orginal list hain usse reverse method ulta kar dega

l = [11,45,3,1,2]
print(l)
print(l.index(1))
print(l)

l = [11,45,3,1,2]
print(l)
print(l.count(1)) # counts occurence of 1
print(l)


l = [11,45,3,1,2]
print(l)
m=l
m[0] = 0
print(l)

l = [11,45,3,1,2]
print(l)
m=l.copy() # Better than above method
m[0] = 0
print(l)

l = [11,45,3,1,2]
print(l)
l.insert(1,899)
print(l)

l = [11,45,3,1,2]
print(l)
m = [900,1000,1120]
l.extend(m)
print(l)

l = [11,45,3,1,2]
print(l)
m = [900,1000,1120]
k = l+m
print(k)
print(l)