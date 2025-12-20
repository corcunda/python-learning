# 'and' - Both of conditions must be true
# 'or'  - One of the conditions must be true
# 'not' - Aks to returns the opposite boolean of what you just did

# Chaining is in order
print(1 < 2 < 3)                # True      (1<2) is true - (2<3) is true
print(1 < 2 > 3)                # False     (1<2) is true - (2>3) is false


# 'and' - Chaining with logical operator
print(1 < 2 and 2 < 3)              # True
print(1 < 2 and 2 > 3)              # False
print('h' == 'h' and 2 == 2)        # True
print(('h' == 'h') and (2 == 2))    # True


print('------------------------')
# 'or'
print(1 == 1 or 2 == 2)             # True
print(100 == 1 or 2 == 2)           # True
print(100 == 1 or 2 == 200)         # False


print('------------------------')
# 'not'
print(not 1==1)                     # False
print(not(1==1))                    # False
print(1!=1)                         # False
print(not 400>5000)                 # True

