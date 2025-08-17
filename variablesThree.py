x = 4 # Global variable
print(x)
def hello():
    x = 5
    print(f"The local x is {x}")
    print("Hello Ankita!")
print(f"The global x is {x}")
hello()
x = 5
print(f"The global x is {x}")