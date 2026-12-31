'''
Given an array containing the marks of students, print all the marks greater than or equal to 40.

Input: [25, 65, 80, 35, 90, 40]


'''
ls =  [25, 65, 80, 35, 90, 40]

new_list = []
for i in ls:
    if( i >= 40):
        new_list.append(i)

print(new_list)



