'''
Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element. (10 Marks)

'''

ls = [22 , 25 , 40, 60 , 70 , 90]
key = int(input())

left = 0
right = len(ls)-1
comparison = 0

while left <= right :
    mid = (left+right)//2

    if(ls[mid]== key ):
        print(mid)
        comparison = comparison +1
        break


    elif(ls[mid] < mid ):
        right = mid -1
        comparison = comparison +1

    else:
        left = mid + 1
        comparison = comparison +1

else:
    print("-1")
        
