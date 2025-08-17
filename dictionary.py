# Dictionary is combination of key value pairs
dic  = {
    "Ankita": "Human Being",
    "Spoon" : "Object"
}
print(dic["Ankita"])

dic = {
    344 : "Ankita", # 344-> key hain, "Ankita" -> value hain
    56 : "Shuvam",
    678 : "Zakir",
    567 : "Neha"
}
print(dic[567])

info = {'name':'Karan','age':19,'eligible':True}
print(info)
print(info.keys()) # Prints all keys of the dictionary
print(info.values()) # Prints all the values of the dictionary
#To iterate over all the keys of the dictionary
for key in info.keys():
    print(info[key])
# Iterating all the keys one by one and printing their values
for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}") 
# Accessing single values
print(info['name']) # This gives erroe if the key is not present
print(info.get('eligible'))
print(info.get('name')) # This doesn't give error
print(info.get('name2')) # see no error rather None is printed as name2 is not present in the dictionary
# But if the ekey is present then both prints same value

info = {'name':'Karan','age':19,'eligible':True}
print(info.items()) # It gives key value pairs
for key, value in info.items(): # The tuple wull be unpacked
    print(f"The value corresponding to the key {key} is {value}") 
# Dictionary are used for mapping