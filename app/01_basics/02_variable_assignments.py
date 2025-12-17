# Rules:
# 1. Variables can not start with a number
# 2. There can be no spaces in the name
# 3. Can't use any of these symbols: !@#$%^&*()-+=~`[]{}|\;:'",.<>/?
# 4. Best practice is to use lowercase letters and underscores to separate words (PEP 8 style guide)
# 5. Avoid using words that have special meaning in Python (reserved words) like "print", "list", "str", etc.
# 6. Global variables should be in all uppercase letters with underscores to separate words

a = 5
print('Variable a:', a)
print('Type of variable a:', type(a))

a = 10.3
print('Variable a after reassignment:', a)
print('Type of variable a after reassignment:', type(a))

# logic of variable names
my_income = 100
tax_rate = 0.1
my_taxes = my_income * tax_rate
print('My taxes:', my_taxes)



