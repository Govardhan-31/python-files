# num=[6,8,1,4,9,10,20,100,32,56,76,23,54,1] #first element should highest number

# n=len(num)
# print(n)

# max=num[0]

# for i in range(n):
#     for j in range(n-1):
#         if(num[j]>max):
#             max=num[j]
#             break
# print(max)


#Find the smallest number in a list using a double for loop.
# nums = [45, 12, 78, 3, 56, 9, 23]
# n=len(nums)
# min=nums[0]
# for i in range(n):
#     for j in range(n):
#         if(nums[j]<min):
#             min=nums[j]

# print("smallest number:",min)

#2.Count how many even and odd numbers are present in a list.
nums = [12, 15, 18, 21, 24, 27, 30]
even=0
odd=0

for i in range(len(nums)):
    if nums[i]%2==0:
        even=even+1
    else :
        odd=odd+1
print("total even numbers:",even)
print("total odd numbers:",odd)