# nums=[10,20,30]
# print(nums,type(nums))
# n=int(input("enter the no of elements "))

# nums=[]
# for i in range(n):
#     print("enter the element at",i,";",end="")
#     num=int(input())
#     nums.append(num)

# nums=eval(input("enter the list"))
# nums=list(map(int,input("enter the elements").split()))
# print(nums)
# for i in range(len(nums)):
#     print(nums[i])
#
# nums=list(map(int,input("enter the elements").split()))

# nums=list(map(int,input("enter the elements").split()))
# m=max(nums)
# j=nums[0]
# for i in range(len(nums)):
#     if m != nums[i] and nums[i]>j:
#         j=nums[i]
# print(j)

# num=int(input("enter the number"))
# sum=0
# while num!=0:
#     rem=num%10
#     sum+=rem
#     num//=10
# print(sum)

#reverse

#
# def last(nums,ele,i):
#
#     if i==len(nums):
#         return -1
#     if nums[i]!= ele:
#         return last(nums,ele,i+1)
#     else:
#         ans= last(nums,ele,i+1)
#         if ans==-1:
#             return i
#         else:
#             return ans
#
# nums=[10,30,40,30]
# print(last(nums,30,0))

# def tower(n,source,helper,destination):
#     if n==1:
#         print(source,destination)
#         return
#     tower(n-1,source,destination,helper)
#     print(source,destination)
#     tower(n-1,helper,source,destination)
# n=3
# tower(n,'s','h','d')

# m=[]
# row=int(input("enter row: "))
# col=int(input(("enter col: ")))
# for i in range(row):
#     num=[]
#     for j in range(col):
#         n=int(input())
#         num.append(n)
#     m.append(num)
# print(m)
# m=[[5, 6, 7], [8, 4, 3], [4, 5, 6]]
# for row in m:
#     for i in row:
#         print(i,end=" ")
#     print()

# m=[]
# row=int(input("enter rows: "))
# for i in range(row):
#     print("enter row ",i,end=" ")
#     num=list(map(int,input().split()))
#     m.append(num)
# print(m)
# s=input("enter the string: ")
# c=s.count("he")
# print(c)
#
# s="1020%03"
# n=0
# for i in s:
#     if not i.isdigit():
#         break
#     n=n*10+int(i)
#     print(n)
# print(n)
# s.re









