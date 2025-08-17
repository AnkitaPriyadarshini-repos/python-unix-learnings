marks = [12,56,32,98,12,45,1,4]
# index, mark likne se tuple will be unpacked where index will be 1st value of the tuple and mark will be 2nd value of the tuple
for index, mark in enumerate(marks):   # Using enumerate function
    print(mark)
    if(index == 3):
        print("Ankita, awesome!")
    
# By default index 0 se start hoti hain, but we can specify a different starting index by passing it as an argument to the enumerate function
marks = [12,56,32,98,12,45,1,4]
for index, mark in enumerate(marks, start=1):   # Using enumerate function
    print(mark)
    if(index == 3):
        print("Ankita, awesome!")
    