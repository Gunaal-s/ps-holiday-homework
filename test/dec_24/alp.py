'''
Given an array of strings, find the string that comes first alphabetically without using any library functions. 
'''

ls = ["orange", "lemon", "lime", "grapefruit", "tangerine"]

if ls is None or len(ls) == 0:
    print("INVALID")
else:
    result = ls[0]
    
    for word in ls:
        if word < result:
            result = word
            
    print(result)
