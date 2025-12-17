from pathlib import Path

# create and write inside a text file
with open("01_basics/myfile.txt", "w") as file:
    file.write("First Line\n")
    file.write("Second Line")

# can also do like this:
# content = "First Line\nSecond Line"
# with open("01_basics/myfile.txt", "w") as file:
#     file.write(content)


# open the file
myfile = open("01_basics/myfile.txt")
# myfile = open("01_basics/wrong_name.txt") # it will throw an error because the file doesn't exists



# read method
print(myfile.read())
# in order to read again, you need to reset the cursor
myfile.seek(0)
contents = myfile.read()
print(contents)


# get each line as a list
myfile.seek(0)
lines = myfile.readlines()
print('Lines:',lines)


# don't forget to close
myfile.close()

# whit this we don't have to worry to close the file
with open("01_basics/myfile.txt") as my_new_file:
    fileContent = my_new_file.read()

print('WITH:',fileContent)




# MODE READ ('r') - read only
with open("01_basics/myfile.txt", 'r') as f:
    print('READ:',f.read())


# MODE APPEND ('a') - add more lines to the end of the file
with open("01_basics/myfile.txt", 'a') as f:
    f.write('\nNEW LINE!')
with open("01_basics/myfile.txt", 'r') as f:
    print('READ:',f.read())

# MODE WRITE ('w') - write only (overwrite files or create new)
with open("01_basics/aaaa.txt", 'w') as f:
    f.write('I CREATED THIS FILE')
Path("01_basics/aaaa.txt").unlink()


# MODE READ AND WRITE ('r+') - read and write
# with open("01_basics/myfile.txt", 'r+') as myfile:
#     print('READ:',myfile.read())

# MODE WRITE AND READ ('w+') - write and read (overwrites existing files or create new files)
# with open("01_basics/myfile.txt", 'w+') as myfile:
#     print('READ:',myfile.read())









