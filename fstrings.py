# f-strings are used in string formatting
letter = "Hey my name is {} and i am from {}"
country = "India"
name = "Ankita"
print(letter.format(name,country))

letter = "Hey my name is {1} and I am from {0}"
country = "India"
name = "Ankita"
print(letter.format(country,name)) # This is not convenient so we use f-strings
print(f"Hey my name is {name} and I am from {country}")
print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")

txt = "For only {price:.2f} dollars!" #It takes upto 2-decimal places
print(txt.format(price = 49.09999))

price = 49.09999
txt = f"For only {price:.2f} dollars!"
print(txt)

print(f"{2*30}")
print(type(f"{2*30}"))