'''
Given an array of integers, count the number of occurrences of the maximum number
'''

ls = [ 2 , 4 , 6 , 6,6 ,5 , 2]
maximum = ls[0]

count = 0

for i in ls:
    if(maximum < i ):
        maximum = i

for i in ls:
    if ( maximum == i):
        count = count+1
print( count)