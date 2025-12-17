# Immutability - String does not support item assignement
# name = "Sam"
# name[0] = P

name = "Sam"
last_letters = name[1:]
name2 = "P"+last_letters
print("Changing to Sam to Pam:", name2)

x = "Hello World"
print(x+ " it is beautiful outside!")
x = x+ " it is beautiful outside!"
print(x)


# printing 10 times the letter
letter = "z"
print(letter*10)


# Some built in method
x = "Hello World"
print(x.upper())
print(x.lower())
print(x.split())
print(x.split('o'))
