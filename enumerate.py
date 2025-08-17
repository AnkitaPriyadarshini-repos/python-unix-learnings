# mujhe ek liste ke saare elements ko iterate karna hain aur bolo ki woh ek particular element konse index par hain
marks = [12,56,32,98,12,45,1,4]
index = 0
for mark in marks:
    print(mark)
    if(index == 3):
        print("Ankita, awesome!")
    index += 1