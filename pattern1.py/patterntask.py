# #square pattern
# # n=5
# # for r in  range(n):
# #     for c in range(n):
# #         print("*",end=" ")
# #     print()

# #hallow square---
# n=5
# for r in range(n):
#     for c in  range(n):
#         if r==0 or c==0 or r==(n-1) or c==(n-1):
#               print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()


#Right angle triangle----->

# n=5
# for r in range(n):
#     for c in range(r+1):
#         print("*",end=" ")
#     print()


# n=8
# for r in range(n-1):
#     for c in range(r):
#         print("*",end=" ")
#     print(" ")


# n=9
# for r in range(n-1,-1,-1):
#     for c in range():
#         print("*",end=" ")
    
#     print()
   


#equilateral trianle
# n=5
# for r in range(5):
#     for c in range(9):
#         if r-4 <=c <=4+r:
#          print("*",end=" ")
#         else:
#            print(" ",end=" ")
#     print()


#reverse

# n=5
# for r in range(n+1,-1,-1):
#     for c in range(9):
#         if r+4 <=c <=4-r:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#         # print("*",end=" ")
#     print()
# n = 5

# for r in range(n):
#     for c in range(2*n-1):
#         if r <= c <= 2*n-2-r:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()
n = 5
for r in range(n):
    for c in range(9):
        if r <=c <=8-r:
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()