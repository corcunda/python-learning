# Sets are unordered collections of unique elements.
# Meaning there can only be one representative of the same object.


myset = set()
print('Empty Set:', myset)

myset.add(1)
print('Add:', myset)

myset.add(2)
print('Add again:', myset)

myset.add(2)
print('Add same value:', myset)     # only add unique values


mylist = [1,1,1,1,2,2,2,3,3,3,3,3]
mylist = set(mylist)                # cast as a set
print('Cast list as a set:', mylist)


test = set('Mississippi')
print('TEST:',test)