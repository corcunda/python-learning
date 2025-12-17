# String interpolation - stick a variable into a string
# Method 1: .format()   (method)
# Method 2: f-strings   (formatted string literals)

# .format()
print('This is a string {}'.format('INSERTED'))
print('The {} {} {}'.format('fox', 'brown', 'quick'))
print('The {2} {1} {0}'.format('fox', 'brown', 'quick'))
print('The {q} {b} {f}'.format(f='fox', b='brown', q='quick'))

# float formatting with .format()
result = 100/777
print('Full result:' + str(result))
print('The result was {r}'.format(r=result))
print('The result was {r:1.3f}'.format(r=result))   # Float formatting follows "{value:width.precision f}"

result = 104.12345
print('The result was {r:1.2f}'.format(r=result))


# f-strings
name = "José"
print(f"Hello, this name is {name}")
name = "Sam"
age = 3
print(f'{name} is {age} years old.')


print('Python {r}!'.format(r='rules'))