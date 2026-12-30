'''
Given a string, write a program to count and print the total number of vowels (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels.

'''

ls = ["apple" , "orange" , "strawberry" , "pineapple" , "grapes"]

for i in ls:
    if ( i[0] == "a") or ( i[0] == "e") or( i[0] == "i") or( i[0] == "o") or( i[0] == "u") or( i[0] == "A") or( i[0] == "E") or( i[0] == "I") or( i[0] == "O") or( i[0] == "U"):
        print(i)