#Find GCD between 3 numbers (5 marks)



a= int(input())
b = int(input())
c = int(input())

gcd = 0

if ( a< b) and a<c:
    small = a
elif(b<a) and ( b <c):
    small = b
else:
    small = c

for i in range(1,small):
    if(a % i==0) and ( b% i ==0) and (c % i == 0):
        gcd = i

print(gcd)
    