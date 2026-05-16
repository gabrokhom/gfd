# rivision Dictenerys
student={
    'name':'Gabriel', # name here is the KEY and Gabriel is the value
    'age':'15', # you dont need '' for 15 alone
    'grade avrige':'7,4 out of 10',
    'surname':'khomasuridze'
}

# accsesing value
print(student['name'])

# adding ne item
student['Favorite class']='History'
print(student)

# update value/changing the value
student['grade avrige']='7,0 out of 10'

# # remove item
# option 1
# student.pop('surname') # you need to write the KEY
# print(student)

# option 2 delete

del student['surname']
print(student)

# cheking if item is in the list

if 'age' in student:
    print(student)

# how to get the length

print(len(student))

# printing all KEYs

print(student.keys())

# printing all the values

print(student.values())

# printing both KEYs and Values

print(student.items())

# looping fru the dictionary

for item in student.values():# this time it's just values but you can change it to KEY's
    print(item)

