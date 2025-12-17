# Dictionaries are unordered mappings for storing objects. 
# Previously we saw how lists store objects in an ordered sequesnce, dictionaries use a key-value pairing instead.
# This key-value pair allows users to quickly grab objects without needing to know an index location
# Dictionaries use curly braces and colons to signify the keys and their associated values.

# {'key1':'value1','key2':'value2'}
# (associative array)

# So when to choose a list and when to choose a dictionary?

# Dictionaries: Objects retrieved by key name.
# Unordered and can not be sorted

# Lists: Objects retrieved by location.
# Ordered Sequence can be indexed or sliced.


my_dict = {'key1':'value1','key2':'value2'}
print(my_dict)
print('Key1:', my_dict['key1'])

prices_lookup = {'apple':2.99, 'oranges':1.99, 'milk': 5.80}
print('Apple Price:', prices_lookup['apple'])


d = {'k1':123,'k2':[0,1,2],'k3':{'insideKey':100}}
print('K2:',d['k2'])
print('K2 2:',d['k2'][2])
print('K3 insideKey:',d['k3']['insideKey'])


d = {'k1':['a','b','c']}
mylist = d['k1']
letter = mylist[2]
print('mylist:',mylist)
print('letter:',letter.upper())
letter = d['k1'][2]
print('letter:',letter)


# add keys
d = {'k1': 100, 'k2': 200}
d['k3'] = 300
print('Add:', d)
d['k1'] = 'New value'
print('Overwrite:', d)


# usefull methods
d = {'k1': 100, 'k2': 200, 'k3': 300}
print('Keys:',d.keys())         # returns all keys
print('Values:',d.values())     # returns all values
print('Items:',d.items())        # returns all the pairings together


