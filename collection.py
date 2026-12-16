

# t=tuple((12,67,99,45,"hello",True,45))
# t=list((12,67,99,45,"hello",True,45))


# t=(12,67,99,45,"hello",True,45)
# l=list(t)
# l.append("a")
# l.insert(3,"b")
# l.remove(True)
# print(l)
# t=tuple(l)

# print(t)
# print(type(t))
# print(len(t))

#---------------------------------------------------------------------------------------------->


# set()---> collection of values-->{}-->it is declared with curly braces
# set is unordered


# s={45,89,12,77,34}
# print(s)----unordered

# s={45,89,12,77,34,12}
# print(s)----->does not allows the duplicate values,does not calculate the duplicate values length

# s={45,89,12,77,34,12}
# print(s)
# print(len(s))

# -->there is no index numbers and slicing concept,it is not possible for printing perticular number if remove something or add we have some methods

# add methods:
#add()
#update()

# removing method:
# remove(value)
#pop()
#clear()
#del()---delete entire variable
#discard()--it is used for removing purpose

#-------------------------------------------------------------------------------------------------
#extra----->
#1.union---->
#discard

#--------------------------------------------------


#pop(index)--we dont have index numbers but we use pop,pop will delete last value it is unordered in sets but every time change last value but deleted the last value


# s={45,89,12,77,34,12,"india","hello",0,100,True,False}
# names={"kavya","vamshi","ajay","siri","harish"}
# s.remove(89)
# s={45,89,12,77,34,12,"india","hello",100}
# s.pop()
# r=s.pop()
# print(r)

# names=["kavya","vamshi","ajay","siri","harish"]
# names={"kavya","vamshi","ajay","siri","harish"}

# r=names.pop()
# print(names)
# s.extend(s)
# names.extend(s)
# s.add(56)-----<{34,35,56,89,12,77}---sequence changed
# s.add(56)
# s.update((names))
# print(names)


# s={45,89,12,77,34,12,"india","hello",100}
# s.clear()
# print(s)
# print(len(s))
#-----------------------><-------------------------------
# s={45,89,12,77,34,12,"india","hello",100}
# del s
# print(s)
# print(len(s))


# s={45,89,12,77,34,12,"india","hello",100}
# s.remove(89)
# print(s)
# print(len(s))---it remove  s only existing value ,if we wrote non existing value throwing as an arror

# s={45,89,12,77,34,12,"india","hello",100}
# s.remove(9)
# print(s)
# print(len(s))

#------------discard()-------------------------------------

# s={45,89,12,77,34,12,"india","hello",100}
# s.discard(89)
# s.discard(9)
# print(s)
# print(len(s))
#--------------------------------------------------

# s={45,89,12,77,34,12,"india","hello",100}
# names={"kavya","vamshi","ajay","siri","harish"}
# s.discard(9)
# print(s)
# print(len(s))
#------------------------------------------
#extra------------>
#1.union------>combining both the sets,does not print duplicate values
#2.interset--->both the common values---
#3.symmetric_difference--->uncommon values,does not print duplicate


#--------------union-------------------------------->
# s={45,89,12,77,34,12,"india","hello",100}
# names={"kavya","vamshi","ajay","siri","harish"}
# print(s.union(names))
# print(s)
# print(len(s))

#-----------------------------interset--------------------------->
# s={45,89,12,77,34,12,"india","hello",100}
# names={"kavya","vamshi","ajay","siri","harish",100}
# print(s.intersection(names))
# print(s)
# print(len(s))

#-----------------------------------symmetric_diffrence------------------
# s={45,89,12,77,34,12,"india","hello",100}
# names={"kavya","vamshi","ajay","siri","harish",100} 
# print(s.symmetric_difference(names))
# print(s)
# print(len(s))

#------------------------------------------------------------------------------------------------->



#----------------------------------------dictionary----------------------------------------------->
#--->key value pair
#--->keys should be immutable
#--->value should be mutable
#--->key will act as index
#--->no slicing,keys are unique,doesn,t allows duplicates
#---------------------------------------->dictionary methods:-------------------------------->
#1.get()
#2.value()
#3.keys()
#4.Items()
#-------------------------------------------------------------------------------------------->
user_name="govardhan"
student={
    "id":108,
    "name":user_name,
    "age":22,
    "course":"Java"
}
print(student["id"])
print(student["name"])
print(student["age"])
print(student["course"])
print(student.keys())
print(student.values())
print(student.get("course"))
print(student.items())

print("hello from python")
