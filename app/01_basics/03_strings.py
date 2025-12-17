# Strings are ordered sequences of characters used to store and manipulate text
# Because of it we can use indexing and slicing to grab sub-sections of the string
# Indexing notation uses square brackets [] notation after the string (or variable assigned to a string)
# Indexing allows you to grab a single character from the string

# Character     : h  e  l  l  o
# Index         : 0  1  2  3  4
# Reverse Index : 0 -4 -3 -2 -1

# Slicing allows you to grab a sub-section of multiple characters, a "slice" of the string.
# This has the following syntax: [start:stop:step]
# start is a numerical index for the slice start
# stop is the index you will go up to (but not including)
# step is the size of the "jump" you take from start to stop

print('hello')
print("world")
print(" I'm going on a run ")
print('hello \nworld')          # new line (/n)
print('hello \tworld')          # tab space (/t)

print('lenght: ', len('hello'))         # length function


# Indexing
mystring = "Hello World"
print('Index character:', mystring[0])  # H
print('Index character:', mystring[8])  # r
print('Index character:', mystring[-2]) # l

# Slicing
mystring = "abcdefghijk"
print('Slice character:', mystring[2:])  # c till the end
print('Slice character:', mystring[:3])  # it will get the letter c (its confusing because the stop is up to and not including)
print('Slice character:', mystring[3:6]) # def from the middle of string
print('Slice character:', mystring[1:3]) # bc from the middle of string

# Steps
mystring = "abcdefghijk"
print('Step size:', mystring[::])       # all string
print('Step size:', mystring[::2])      # jump one letter
print('Step size:', mystring[2:7:2])
print('Step size:', mystring[::-1])     # reverse trick


print('tinker'[1:4])