#function to find even or odd
#1.Write a function to check whether a given number is even or odd.


# def evenOrodd(n):
#     if n%2==0:
#         return n,"is even"
#     else:
#         return n,"is odd"
# result1=evenOrodd(56)
# print(result1)

#2.Write a function to check whether a number is positive, negative, or zero.

#Example: checkNumber(-10) → -10 is negative
# def positiveOrnegaive(n):
#     if n>0:
#         return n, " positive"
#     elif n<0:
#         return n,"negative"
#     else:
#         return n,"zero"
# result=positiveOrnegaive(-22)
# print(result)

#3.Write a function to find the greater number between two numbers.


# def greaternumber(a, b):
#     if a > b:
#         return a, "is greater"
#     elif b > a:
#         return b, "is greater"
#     else:
#         return "Both are equal"

# result = greaternumber(10, 5)
# result1 = greaternumber(5, 10)

# print(result)
# print(result1)

#4.Write a function to find the smallest number between two numbers.

# Example: smallestNumber(15, 8) → 8 is smallest
# def smallestnumber(a,b):
#     if a<b:
#         return a,"is smallest number"
#     elif b<a:
#         return b,"is smallest number"
#     else:
#         return "both are equal"
# result=smallestnumber(4,8)
# result1=smallestnumber(8,4)
# print(result)

#5.Write a function to check whether a number is divisible by 5
#Example: divisible(35) → 35 is divisible by 5

# def divisible(a):
#     if a%5==0:
#         return a,"it is divisible by 5"
#     else:
#         return a,"it is not divisible by 5"

# result=divisible(35)
# result1=divisible(34)

# print(result)
# print(result1)
#6.Voting Eligibility -----Write a function to check whether a person is eligible to vote (age 18 or above).

#Example: voting(20) → Eligible to vote
# def voting(a):
#     if a>=18:
#         return a,"eligible for vote"
#     else:
#         return a,"not eligible for vote"
# result=voting(20)
# result1=voting(17)
# print(result)

#7.Write a function to check whether a number is divisible by both 3 and 5.

# Example: checkDivisible(15) → 15 is divisible by both
# def divisible(a):
#     if a%3==0 and a%5==0:
#         return a,"it is divisible by both 3 and 5"
#     else:
#         return("it is not divisible by both 3 and 5")
# result=divisible(15)
# print(result)

#8.Write a function to check whether a student passed or failed.

#Condition: Marks greater than or equal to 35 = Pass.

#Example: result(75) → Pass

# def marks(a):
#     if a>=35:
#         return a,"pass"
#     else:
#         return a,"fail"
# result=marks(75)
# print(result)

#9.Write a function to calculate a student's grade.
# - 90–100 = A
# - 80–89 = B
# - 70–79 = C
# - 35–69 = D
# - Below 35 = Fail
# def grade(a):
#     if a>=90:
#         return a,"A grade"
#     elif a>=80:
#         return a,"B grade"
#     elif a>=70:
#         return a,"C grade"
#     elif a>=35:
#         return a,"D grade"
#     else:
#         return("fail")
# result=grade(34)
# print(result)
        
#10.Leap Year
#Write a function to check whether a given year is a leap year.

# def leapYear(year):
#     if year % 400 == 0:
#         return year, "is a leap year"
#     elif year % 100 == 0:
#         return year, "is not a leap year"
#     elif year % 4 == 0:
#         return year, "is a leap year"
#     else:
#         return year, "is not a leap year"

# result = leapYear(2024)
# print(result)
#-----------------------------------------------
#11.Write a function to print numbers from 1 to n.
# def number(n):
#     for i in range(n):
#         print(i+1)
    
# number(5)
#12.Write a function to print all even numbers from 1 to n.

# def even(n):
#     for i in range(1,n+1):
#         if i%2==0:
#           print(i)
# re=even(10)

#13.Write a function to print all odd numbers from 1 to n.
# def odd(n):
#     for i in range(1,n+1):
#         if i%2!=0:
#           print(i)
# re=odd(11)
#14.Write a function to calculate the sum of numbers from 1 to n.

# def natural(n):
#     total=0
#     for i in range(1,n+1):
#        total=total+i
#     return(total)
# er=natural(10)
# print(er)

#15.Write a function to print the multiplication table of a given number.
# def multiply(n):

#     for i in range(1,11):
#         print(n*i)
#         # print(n,"x",1,"=",n*i)
# er=multiply(5)
# print(er)
            


#16.Write a function to count how many even and odd numbers are present between 1 and n
# def evenOrodd(n):
#     even=0
#     odd=0
#     for i in range(1,n+1):
#         if i%2==0 :
#            even=even+1
#         else:
#             odd=odd+1

#     print("even:",even)
#     print("odd:",odd)
    
# result=evenOrodd(10)

#17.Write a function to calculate the sum of even numbers from 1 to n
# def sum(n):
#     even=0
#     for i in range(1,n+1):
#         if i%2==0:
#             even=even+i
#     print(even)
# result=sum(10)

#18.Write a function to calculate the sum of odd numbers from 1 to n
# def sum(n):
#     odd=0
#     for i in range(1,n+1):
#         if i%2!=0:
#             odd=odd+i
#             print(odd)
# re=sum(15)

#19.Write a function to calculate the factorial of a given number using a for loop
# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print("Factorial:",fact)
# re=factorial(5)

#20.Write a function to count how many numbers between 1 and n are divisible by 3
# def number(n):
#     count=0
#     for i in  range(1,n+1):
#         if i%3==0:
#             count=count+1
#     print("count:",count)
# result=number(20)

#21.Write a function to print all prime numbers between 1 and n
def fun(n):
    for i in range(2, n+1):
        count=0

        for j in range(1, i+1):
            if i % j == 0:
              count = count + 1

        if count==2:
            print(i)

re=fun(20)

