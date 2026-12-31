'''
Find the second maximum in an array of integers assume all elements are unique and no element is repeated again.
'''

nums =  [2 , 6 , 5 ,7 , 8 , 4 , 9]
first_max = nums[0]
sec_max = nums[0]

for i in nums:
    if( first_max < i):
        first_max = i

for j in nums:
    if(sec_max < j) and (first_max != j ):
        sec_max = j

print(sec_max)


