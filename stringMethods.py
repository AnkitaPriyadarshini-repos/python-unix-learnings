#Strings are immutable i.e strings can be changed in-place -> we can make a copy of the string and change it
a="!! Ankita!! Ankita"
print(len(a))
print(a.upper())
print(a.lower())
print(a.rstrip("!")) # this method can strip the trailing exlamations but not the leading ones
print(a.replace("Ankita","John"))
print(a.split(" ")) # split method converts the string to list
blogHeading = "introduction to jS"
print(blogHeading.capitalize()) # capitalize the first letter of the heading and turns rest all letters to lowercase
#centre() -> aligns the string to the centre as per the parameter given
str1 = "Welcome to the console!!"
print(len(str1))
print(len(str1.center(50))) # This adds 25 spaces at the front to align the string as per the parameter given
print(a.count("Ankita"))
print(str1.endswith("!!")) # It is a boolean datatype
str1 = "Welcome to the console!!" # A variable can be over-write in python programming
print(str1.endswith("to",4,10))
# find() seraches first occurences of  a given value and returns the index where it is present
# if the string is not found then it returns -1
str1 = "He's name is Dan . He is an honest man."
print(str1.find("is"))
#Python is an interpreter
print(str1.find("ishh")) # If not found then it returns -1
#print(str1.index("ishh")) # If not found then it gives error
# isalnum() -> to find if your string is an alpha numerical or not
# This method returns True onli if the string consists of A-Z,a-z,0-9 ; or else returns False
str1 = "Welcome to the console!!"
print(str1.isalnum())
str1 = "WelcomeToTheConsole"
print(str1.isalnum())
# isalpha() -> A-Z,a-z then True or else False
str1 = "Welcome00"
print(str1.isalpha())
str1 = "WelcomE"
print(str1.isalpha())
str1 = "hello worlD"
print(str1.islower())
str1 = "We wish you a merry christmas\n"
print(str1) # \n is not one of the printable characters
print(str1.isprintable())
str1 = "    "
print(str1.isspace()) # Returns True if the string contains white space using spacebar or tab
#istitle() returns True only if the first letter of each word of the string is capitalized
str1 = "World Health Organization"
print(str1.istitle())
str1 = "Python is a Interpreted Language"
print(str1.startswith("Python"))
str1 = "Python is a Interpreted Language"
print(str1.swapcase()) # It swaps all the case
str1 = "His name is Dan . He is an honest man."
print(str1.title()) # It capitalises each letter of the word within the string