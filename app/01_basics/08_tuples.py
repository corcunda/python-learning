# Tuples are very similar to lits. However they have one key difference - immutability
# Once an element is inside a tuple, it can not be reassigned
# Tuples use parenthesis: (1,2,3)

t = (1,2,3)
mylist = [1,2,3]
print('Type:', type(t))
print('Type:', type(mylist))

# check length
print('Length:',len(t))

# can use string, numbers, etc
t = ('one',2)
print('t:', t)

# can use slice and indexing
print('Index:', t[0])
print('Index:', t[-1])


# built in method
t = ('a', 'a', 'b')
print("How many 'a':", t.count('a'))
print("Index of the first time which appears 'a':", t.index('a'))



# can't reassign tupples
# t[0] = 'NEW'











