

name=input("enter the name: ")
dept=input("enter the dept")
age=int(input("enter the age"))
print(f"your name is {name} \n your dpt  name is {dept} \n your age is {age}")

n=int(input("num: "))
if n %3 ==0 and n % 5 ==0:
    print("divisble by 3 and 5")
elif n %3==0 :
    print("divisble by 3")
elif n %3==0 :
    print("divisble by 5")
else:
    print("not divisible")

n=int(input("enter the no of rows: "))
for i in range(n,0,-1):
    for j in range(i):
        print("-",end=" ")
    for k in range(n-j):
        print("*", end=" ")
    print()




#pattern
# 1 3 5 7
# 3 5 7 1
# 5 7 1 3
# 7 1 3 5

n=int(input("enter the no of odd nos: "))
end=2*n-1
for i in range(n):
    a=2*i+1
    for j in range(n):
        print(a,end=" ")
        a+=2
        if a>end:
            a=1
    print()

#pattern printing
# - - - *
# - - * * *
# - * * * * *
# * * * * * * *
# - * * * * *
# - - * * *
# - - - *

n = int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(n-i):
        print("-",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print("-",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()

# 3 3 3 3 3
# 3 2 2 2 3
# 3 2 1 2 3
# 3 2 2 2 3
# 3 3 3 3 3

n=int(input("neter the num: "))
s=2*n-1
for i in range(s):
    for j in range(s):
        top=i
        left=j
        right=s-1-j
        down=s-1-i
        x=min(top,left,right,down)
        print(n-x,end=" ")
    print()

