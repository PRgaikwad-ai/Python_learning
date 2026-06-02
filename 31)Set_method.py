# Set in python Day 32

# union() and update()
1 = {5, 4, 6, 7, 9, 2, 4, 6}
s2 = {5, 6, 7, 11, 13, 17}
print(s1.union(s2))

# intersection and intersection_update
cities1 = {"Tokyo", "Madrid", "Barlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
City =cities1.intersection_update(cities2) #value in both section
print(City)

# symetric_differennce and symmetric_difference_update
cities3 = {"Tokyo", "Madrid", "Barlin", "Delhi"}
cities4 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
City5 =cities3.symmetric_difference(cities4) #value in both section
print(City5)


# isdisjoint
p1friend = {"Shubham", "Ram", "Amol", "Gopal1", "Kartik1"}
shfriend = {"Pavan", "Sumedh", "Rohan", "Gopal", "Kartik"}
print(p1friend.isdisjoint(shfriend))

# issuperset():
p1friend1 = {"Shubham", "Ram", "Amol", "Gopal", "Kartik"}
shfriend1= {"Gopal", "Kartik"}
print(p1friend1.issuperset(shfriend1))

# issubset()
p1friend2 = {"Gopal", "Kartik"}
shfriend2 = {"Pavan", "Sumedh", "Rohan", "Gopal", "Kartik"}
print(p1friend2.issubset(shfriend2))

# add():
p1friend3 = {"Gopal", "Kartik"}
p1friend3.add("vishal")
print(p1friend3)

# update():
p1friend4 = {"Shubham", "Ram", "Amol", "Gopal", "Kartik1"}
shfriend4 = {"Pavan", "Sumedh", "Rohan", "Gopal", "Kartik"}
p1friend4.update(shfriend4)
print(p1friend4)

# Remove()/discard()
shfriend5 = {"Pavan", "Sumedh", "Rohan", "Gopal", "Kartik"}
shfriend5.discard("Gopal")
print(shfriend5)

# pop()
p1friend6 = {"Shubham", "Ram", "Amol", "Gopal", "Kartik1"}
print(p1friend6.pop())

# del()
p1friend7 = {"Shubham", "Ram", "Amol", "Gopal", "Kartik1"}
del p1friend7
print(p1friend7)

# clear()
p1friend8 = {"Shubham", "Ram", "Amol", "Gopal", "Kartik1"}
p1friend8.clear()
print(p1friend8)

# check if item exist
info = {"Carla", 19, False, 5.9}
if "carla" in info:
    print("Carla is present. ")
else:
    print("Carla is absent. ")