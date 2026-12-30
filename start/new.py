




# a = (1,2,3,4,5,6,7)
# b = 5 in a
# c = 8 in a
# d = 8 not in a
# e = 5 not in a
# print(b)
# print(c)
# print(d)
# print(e)


# word = "python"
# a = "th" in word
# b = "th" not in word
# print(a)
# print(b)














# Memebership check 

# a=[1,2,3,5,6]

# b=4 in a 
# print(b)



# a=[1,2,3,5,6]

# b=4 not in a 
# print(b)





# Packing and Unpacking

# tuple_a = (1,2,3)
# (s1,s2,s3) = tuple_a
# print(s1)
# print(s2)
# print(s3)


# tuple_a = ('R', 'e', 'd') 
# (s_1, s_2) = tuple_a       #ValueError: too many values to unpack (expected 2, got 3)
# print(s_1) 
# print(s_2)










# Unpacking
# a=('r','e','d')

# (s1,s2,s3)=a 
# print(s1)
# print(s2)
# print(s3)


# a=[10,20,30,40] #[10,20,30,40] or (10,20,30,40) or 10,20,30,40

# s1,*s2=a
# print(s1)
# print(s2)









# packing

# a=10,20,30
# print(a)


# a = [1, 2, 3]

# b = *a,
# print(b)










# a=[1,2,3,4]
# a.pop()
# print(a)

# a.pop(1)
# print(a)


# a.remove(3)
# print(a)




# a={1,2,4,'a','b','b'}
# b={10,20,30,'a','a','b'}

# print(a)
# print(set(b))

# a.add('z')

# print("a: ",a)

# b.update(['x','y'])
# print("b : " ,b)


# b.discard(10)
# print("b: ",b)







# ----------------------------set operators ----------------------------


# Union

# a={1,2,3}
# b={3,4,5}

# c=a|b # or a.union(b)
# print(c)



# Intersection

# a={1,2,3}
# b={3,4,5}

# # c=a & b
# c=a.intersection(b)
# print(c)


# Difference
# a={1,2,3}
# b={3,4,5}

# c=a.difference(b)
# d=b-a
# print(c)
# print(d)




#  Symmetric difference

# a={1,2,3}
# b={3,4,5}

# c=a ^ b
# d=b ^ a

# # c=a.symmetric_difference(b)
# print(c)
# print(d)





# issubset()

# a={1,2,3}
# b={3}

# c=b.issubset(a)

# print(c)


#  issuperset()

# a={1,2,3}
# b={3}

# c=a.issuperset(b)

# print(c)


# isdisjoint()

# a={1,2,3}
# b={4,5}

# c=b.isdisjoint(a)

# print(c)






# name = "Raju" 
# age = 10 
# msg = "Hi {}. You are {} years old." 
# print(msg.format(name, age))



# ------------------------sets ----------------------------------------
# a = {1,2,3,3,3,4,4,5,5,6}
# b = {"a","a","b","b","c","c"}
# print(a)
# print(b)

# a = {"a",[1,2,3]}      #TypeError: unhashable type: 'list'
# print(a)

# a = set([1,2,2,1])
# print(a)

# a = set("apple")
# print(a)

# Accessing Items As sets are unordered, 
# we cannot access or change an item of a set using Indexing, Slicing

# set_a = {1, 3, 6, 2, 9} 
# set_a.add(7) 
# print(set_a)

# adds multiple items to the set, and duplicates are avoided.
# set_a = {1, 3, 9} 
# set_a.update([2, 3,7]) 
# print(set_a)

# set_a = {1, 3, 9} 
# set_a.discard(3)     #set.discard(value) takes a single value and removes if present.
# print(set_a)

# set_a = {1, 3, 9} 
# set_a.remove(5)       # set_a.remove(value) takes a value and remove if it present or raise an error.
# print(set_a)


# ------------------------------ nested lists -----------------------------------------
# list_a = [5, "Six", [8, 6], 8.2] 
# print(list_a[2][1])


# list_a = ["Five", "Six"] 
# print(list_a[1][2])




# ----------------------------- gopi sir class---------------------------------------

# print(2+True)   
# print(2+False)

# nums = [1,11,12,13,14,True,"lax"]
# # print(nums[2])
# # print(len(nums))       #true is considered as 1
# # print(nums.count(1))

# print(type(nums))         #mutable
# print(id(nums))
# print(nums.append(21))      # pop()  removes based on index
# print(nums.remove(1))        #  remove()  re,oves based on element

# data = "pyTh0N"
# print(data.capitalize())    # capitalize ante 1st letter capital aitadi ,migatavanni smalls aitai
# print(data.casefold())      # casefold ante capitals annitini small letters chestadi

# --------------------------------------dictionary ------------------------------------
# dict_a = {"a" : "lucky","b":3}
# print(dict_a["a"])  
# # print(dict_a["c"])     #get() method returns None if the key is not found.
# print(dict_a.get("c"))   
# If we use the square brackets [] , KeyError is raised in case a key is not found in the dictionary. 
# On the other hand, the get() method returns None if the key is not found.

# dict_a = {"a" : "lucky","b":25,"c":"junnu"}
# dict_a["c"]= "hyd"     
# print(dict_a)         #adding and modifying and deleting
# dict_a["b"]="27"
# print(dict_a)
# # del dict_a["c"]          #A dictionary key must be of a type that is immutable.
# print(dict_a)                 # list,dictionary,set is mutable,so we cant use it as key in dictionary
# print(dict_a.keys())
# print(dict_a.values())
# print(dict_a.items())
# print(type(dict_a.items()))
# print(len(dict_a))
# if "c" in dict_a:
#     print("true")
# else:
#     print("False")
# b = dict_a.clear()
# print(b)





































