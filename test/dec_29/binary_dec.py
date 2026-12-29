'''
Binary search: print the number of comparisons in descending order 

'''

ls = [90, 80, 70, 60, 40, 20]
key = int(input())

left = 0
right = len(ls) - 1
comparison = 0

while left <= right: 
    mid = (left + right) // 2
    comparison += 1 

    if ls[mid] == key:
        print(mid)
        break
    elif ls[mid] < key: 
        right = mid - 1  
    else:
        left = mid + 1  
else:
    print("-1")
