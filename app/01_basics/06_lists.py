# Can use indexing, slicing

my_list = [1,2,3]
print(my_list)

my_list = ['STRING', 100, 23.2]
print(my_list)

print(len(my_list))


# slicing and indexing
mylist = ['one', 'two', 'three']
print(mylist[0])
print(mylist[1::])

# concatanating
another_list = ['four', 'five']
new_list = mylist + another_list
print(new_list)

# changing elements
new_list[0] = 'ONE ALL CAPS'
print(new_list)

# add element at the end
new_list.append('six')
new_list.append('seven')
print(new_list)

# remove item from the end of the list
popped_item = new_list.pop()
print(popped_item)
print(new_list)

# remove item from desired position
print(new_list.pop(0))
print(new_list)


# sort and reverse
new_list = ['a','e','x','c','b']
num_list = [4,1,8,3]
new_list.sort()             # occurs in place (returns None)
num_list.sort()             # occurs in place (returns None)
print(new_list)
print(num_list)
new_list.reverse()          # occurs in place (returns None)
num_list.reverse()          # occurs in place (returns None)
print(new_list)
print(num_list)


