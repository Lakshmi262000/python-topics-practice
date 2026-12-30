
# # def greet(word= "python"):
# #     msg = "hello " + word
#     print(msg)

greet("Sai")





def greet(word):
    msg = "hello "+ word
    print(msg)
kai = input("enter ur name : ")
greet(kai )


def greet(a,b):
    print(a ,"",b)
word = "good mrng"            #key word arguments
name = "lachimi"
greet(b = word,a = name)

def greet(a,b):
    print(f"hello {a},my age is {b}")
    a = "lucky"
    b = 26

greet(a="lucky",b=26)

def greet(a,b):
    print(f"hello {a},my age is {b}")
    a = "lucky"                           #keyword arguments
    b = 26

greet(a="lucky",b=26)

def greet(a,b):
    print(f"hello {a},my age is {b}")
    a = "lucky"
    b = 26

greet(b="lucky",a=26)






def greet(a,b):
    print(a,"",b)             #positional arguments
word = "good mrmg"
name = "lux"
greet(name,word)


def greet(a="majili",b = "love you"):
    print(a,"",b)
name = "lachimi"             
msg = "miss you"     
greet(name,msg)
greet()           #default values

# --------------------------------------------------------------------------------------------------

def greet(a="majili",b = "love you"):
    print(a,"",b)
name = "lachimi"
msg = "miss you"
greet(name,msg)




def add_num(num1,num2):
    print(f"sum of two mumbers is {num1+num2}")     #positional
add_num(3,5)

def add_num(num1,num2=11):
    print(f"sum of two numbers is {num1+num2}")     #default
add_num(1)

def add_num(num1,num2):
    print(f"num1 is {num1},num2 is {num2}")         #keyword
add_num(num2 = 2,num1 = 3)

def add_num(*args):
    print(sum(args))                                #args
add_num(2,3)
add_num(9,10,11)
add_num(7,8,9,9,9)

def add_num(**kwargs):
    print(sum(kwargs.values()))                     #kwargs
add_num(num1=8,num2=9,num3=9)




def add(a, b):
    print("Inside function")
    result = a + b
    print(result)
                                                    #  execution order,see clearly
print("Before function")

add(10, 20)

print("After function")





def add(a, b):
    print("START")
    print(a + b)
    print("END")

print("A")                              #  execution order,see clearly

add(2, 3)

print("B")

add(10, 20)

print("C")












def add(a, b):
    print("Inside add")
    return a + b                          #Function calling another function,v.imp execution flow


def calculate():
    print("Inside calculate")
    result = add(10, 20)
    print("Result:", result)


print("Program started")

calculate()

print("Program ended")





def add(a, b):
    print("ADD FUNCTION")            #Function calling another function multiple times
    return a + b


def calculate():
    print("CALCULATE START")

    x = add(2, 3)
    print("x =", x)

    y = add(10, 20)
    print("y =", y)

    print("CALCULATE END")


calculate()









def add_num(*args):
    print("Function started")
    print("args =", args)                    #*args execution flow

    total = sum(args)

    print("total =", total)


print("Before")

add_num(2, 3, 4)

print("After")








def add_num(*args):
    print("Received:", args)             #Multiple *args calls
    print("Sum:", sum(args))


add_num(1, 2)

add_num(10, 20, 30)

add_num(5, 5, 5, 5)











def student(**kwargs):
    print("Function started")            #**kwargs execution flow
    print(kwargs)

    print("Name:", kwargs["name"])
    print("Age:", kwargs["age"])


student(name="Lakshmi", age=23)         






def test():
    print("A")
    print("B")            #Very important: return changes execution flow
    return
    print("C")
    print("D")


print("Start")

test()

print("End")















def add(a, b):
    print("Inside add")         #return sends value back
    return a + b


result = add(10, 20)

print("Result:", result)










def step3():
    print("Step 3")                 #One function → another → another

def step2():
    print("Step 2 - Start")
    step3()
    print("Step 2 - End")

def step1():
    print("Step 1 - Start")
    step2()
    print("Step 1 - End")

print("Program Start")
step1()
print("Program End")








def test(a, b=10, *args, **kwargs):

    print("a =", a)                             #mix positional + default + *args + **kwargs
    print("b =", b)
    print("args =", args)
    print("kwargs =", kwargs)


test(1, 2, 3, 4, 5, x=100, y=200)










def fun():
    print("Inside")


print("A")
fun()
print("B")
fun()
print("C")








def add(a, b):
    print("Adding")
    return a + b


x = add(2, 3)

print("x =", x)

y = add(10, 20)

print("y =", y)









def first():
    print("First start")
    second()
    print("First end")

def second():
    print("Second start")
    third()
    print("Second end")

def third():
    print("Third")


first()









def calculate(*args):
    print("Start")
    total = sum(args)
    print("Total:", total)
    return total


x = calculate(1, 2, 3)

print("X:", x)

y = calculate(10, 20)

print("Y:", y)










def outer():
    print("Outer 1")
                                       imp execution order
    def inner():
        print("Inner")

    print("Outer 2")
    inner()
    print("Outer 3")


print("Start")
outer()
print("End")






def add(a, b):
    return a + b


result = add(10, 20)

print("Addition:", result)

final_result = add(result, 50)

print("Final:", final_result)





def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


sum_result = add(10, 20)

final_result = multiply(sum_result, 5)

print(final_result)






def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def subtract(a, b):
    return a - b


result1 = add(10, 20)

result2 = multiply(result1, 5)

result3 = subtract(result2, 20)

print(result3)












def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def calculate():
    result = add(10, 20)
    result = multiply(result, 5)

    return result


final_result = calculate()

print(final_result)

































# def adding_value(list1):
#     list1+=[3]
# list2 = [0,1,2]           #modifies existing object
# adding_value(list2)
# print(list2)

# def adding_value(list1):
#     list1=list1+[3]
# list2 = [0,1,2]            #creates new object
# adding_value(list2)
# print(list2)


# def adding_value(list1=[]):
#     list1 += [3]
#     print(list1)
# adding_value()
# adding_value([0,1,2])
# adding_value()
# adding_value()


# ----------------------------------------------------------------------------------------

# ------------------------ built in functions ------------------------------------
# print(min(1,2,3,4,5,6,9))
# print(min(-4,5,9,-10))
# print(max(1,2,3,4,5,6))
# print(max(-3,-8,10,9,-7))

# sum_of_numbers = sum([1,-2,4,2]) 
# print(sum_of_numbers)



# from numpy import sort
# # print(math.sqrt(16))

# list_x = [3,9,1,5,6,8,3,1]
# list2 = sorted(list_x)
# print(list2)
# print(id(list_x))
# print(id(list2))

# list_x = [3,9,1,5,6,8,3,1]
# list2 = sorted(list_x,reverse = "true")
# print(list2)



# def factorial(n):   # Recursive Function = a function calls itself
#     if n == 1:        # Base Case
#         return 1                   #A recursive function terminates when base condition is met
#     return n * factorial(n-1)    # Recursion
# num = int(input("enter :"))
# result = factorial(num)
# print(result)


# -----------------------------   List Methods  ---------------------------------

# list1 = []
# for i in range(1,5):
#     list1.append(i)
# print(list1)


# list1 = [1,2,3,4]
# list2 = [5,6,7,8]
# list1.extend(list2)
# print(list1)


# list_a = [0,9,8,7]
# list_a.insert(2,3)
# print(list_a)

# list_a = [1,2,9,8,7]
# list_a.pop()
# print(list_a)

# list_a = [1,2,3,9,8,3,7]
# list_a.remove(9)
# print(list_a)



# list_a = [1,2,3,9,8,3,7]
# list_a.clear()
# print(list_a)

# list_a = [1,2,3,9,8,3,7]
# index = list_a.index(3)
# print(index)

# list_a = [1,2,3,9,8,3,7]
# count = list_a.count(3)
# print(count)

# list_a = [1,2,3,9,8,3,7]
# list_a.sort()
# print(list_a)

# list_a = [1,2,3,9,8,3,7]
# sorted_list = sorted(list_a)
# print(sorted_list)








# def args(**a):
#     print(a['name'],a['age'])


# c=[1,2,3,4,5,6]
# k={"name":"sai","age":26}
# # args(c)

# args(**k)



# def greet(age,name='lucky'):
#     print(f"my name is {name} ,my age is {age}")

# a='sai'
# b=26


# greet(name=a,age=b)



# def greet(age=26,name='lucky'):
#     return (f"my name is {name} ,my age is {age}")

# a='sai'
# b=26

# result=greet(a,b)

# print(result)




# def reference(b):
#     b+=[3]  #+= → modify existing object
#     print("variable b:",b)

# a=[1,2] # a and b should use the same list [1,2]
# reference(a)
# print("variable a:",a)





# def reference(b):
#     b=b+[3]  # + → create new object
#     print("variable b:",b)

# a=[1,2] # a and b should use the same list [1,2]a
# reference(a)
# print("variable a:",a)




# a=[1,2,3,5,7,8,11,4,6,15]
# # print(sum(a))

# c=0
# for index,i in enumerate(a):
#     print(index,i)
#     print(a[i])

# # print(c)







# a=[1,2,3,5,7,8,11,4,6,15]
# # print(sum(a))

# c=0 

# for i in a:
#     c+=i

# print(c)


# print(sorted(a))




# a=[1,5,2,4,8,562,3,0]

# a.sort() # sort the original list

# b=sorted(a) # sorted and created new list

# print(f"a.sort(): `id of a:  {id(a)}` a after sort {a}" )
# print(f"b.sorted(): `id of b:  {id(b)}` b after sorted {b}" )










# def get_largest_sqr(list_x):      
#     len_list = len(list_x)      
#     for i in range(len_list):       
#         x = list_x[i]    
#         list_x[i] = x * x    
#         largest = max(list_x)      
#         return largest  
    
# list_a = [1,-3,2]  
# result = get_largest_sqr(list_a)  
# print(result)








# a=5
# c=1
# for i in range(1,a+1):
#    c*=i 

# print(c)



# def natural(h):
#     if h == 1 or h==0:
#         return 1
#     print(f'h value after recursion: ',h)
#     return h* natural(h-1)
    


# a = 6

# print(natural(a))
# print(a)






# a=[[1,2,3],[4,5,6]]
# print(a[0])
# print(a[0][0])

# print(a[0:3])




# l1=[1,2,3]

# l1.append(4) # append single item
# print(l1) #  output: [1, 2, 3, 4]

# l1.append([9,8]) #append multiple items
# print(l1) # output: [1, 2, 3, 4, [9, 8]]



# a=[1,2,3]
# b=[4,5,6]

# a.extend(b)
# print(a) # output: [1, 2, 3, 4, 5, 6]






# a=[1,2,2,4,3,4,5,2,0]
# print(a.count(4))