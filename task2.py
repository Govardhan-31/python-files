#1.

# nums = [5, 4, 8, 1, 3,9, 2, 10, 6, 7]
# for i in range(len(nums)):
#     if nums[i]%2==0:
#      print(nums[i],"these  all are  even numbers")
# else:
#      print("it is all odd numbers") 


#1.Print all even numbers from the given list.
# nums = [5, 4, 8, 1, 3,9, 2, 10, 6, 7]
# for i in range(len(nums)):
#     if i%2==0:
#      print(i,"even")

#2.Print all odd numbers from the given list.

# nums = [12, 15, 18, 21, 24, 27, 30]
# for i in range(len(nums)):

#     if nums [i]%2!=0:
#         print(nums[i],"odd")


#3.Find the sum of all numbers in a list using a single for loop.
# nums = [10, 20, 30, 40, 50]    
# score=0
# for i in nums:
#     score=score+i
 
    
# print("sum of all:",score)

#4.Find the sum of all even numbers in this list using a single for loop.
# nums = [10, 15, 20, 25, 30, 35, 40]
# score=0
# for i in nums:
   
#     if  i%2==0:
#      score=score+i

# print("sum of all even numbers:",score)

#5.Find the greatest number in a list using a single for loop.
#Find the smallest number in a list using a single for loop.

#5.Print only the numbers divisible by 5
# nums = [10, 23, 35, 42, 50, 67, 75]
# for i in range(len(nums)):
#     if nums [i]%5==0:
        
#         print(nums[i],"it is divisible by 5")

#6.Count how many positive and negative numbers are present
# nums = [10, -5, 20, -15, 0, 30, -25]
# positive=0
# negative=0
# for i in range(len(nums)):
#     if nums[i]>0:
    
#        positive=positive+1
     
#     elif nums[i]<0:
#      negative=negative+1
        
# print("total positive numbers:",positive)
# print("total negative numbers:",negative)


#7.Print the squares of all numbers in a list
# nums = [2, 3, 4, 5, 6]
# for i in range(len(nums)):

#         print(nums[i]**2)

#8.Find the greatest number in a list using a single for loop
# nums = [45, 12, 89, 23, 67, 34]

#9. Reverse a string using a single for loop
# user = "python"
# rev=""
# for i in range(5,-1,-1):
#     ab=user[i]
#     rev=rev+ab
# print(rev)
# if user==rev:
#         print("reverse string:",rev)


#10.Check whether a given string is a palindrome or not
# user = "madam"
# rev=""
# for i in range(len(user)-1,-1,-1):
#     ab=user[i]
#     rev=rev+ab
# print(rev)
# if user==rev:
#     print("it is palindrom")
# else:
#     print("it is not a palindrom")

#11.Count the number of vowels in a given string.
# user = "programming"
# count=0
# for i in range(len(user)):
#     if user[i] in "aeiou":
#         count+=1
# print("tottal vowels:",count)
# 
