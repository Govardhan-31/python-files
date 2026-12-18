
#1.Check whether 35 is divisible by 5.

num=35
if num%5==0:
    print("it is divisible by 5")
else:
    print("it is not divisible by 5")

#2: Check whether -10 is positive or negative.

num=-10
if num>0:
    print("positive")
else:
    print("negative")

# 3: Find the greater number.

a=45,b=25
if a>b:
    print("a is greater than b")
elif b>a:
    print("b is greater than a")
else:
    print("both are equal")

# 4: Check whether 80 is between 50 and 100.

num=80
if num>50 and num<100:
   print("number is between 50 and 100")
else:
      print("number is not between 50 and 100")

# 5: Check whether 24 is divisible by both 2 and 3
num=24
if num%2==0 and num%3==0:
   print("it is divisible by both 2&3")
else:
     print("it is not divisible by both 2&3")


#6.Write a program to check whether a number is positive or negative.
num=-2
if num>0:
    print("positive")
elif num<0:
    print("negative")    
else:
    print("zero")  


#7.Equal or Not Equal: Check whether two numbers are equal or not.
a=15
b=5
if a==b:
    print("a is equals to b")
else:
    print("a is not equal to b")

#8.Check whether a person is a child below 17  or Adult above 18
a=18
if a>=18:
    print("adult")
else:
    print("child")   

#9.check whether a number is even or odd
num=21
if num%2!=0:
    print("it is odd")
else:
    print("it is even")


#10.Check whether a student passed or failed (passing marks are 35).
num=35
if num>=35:
    print("pass")
else:
    print("fail")
