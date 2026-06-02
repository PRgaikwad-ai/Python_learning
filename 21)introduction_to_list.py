# Introduction to lists day 22
mark = [3, 5, 7, 9, "Python", True, "Shubham", 46, 5646, 56]
print(mark)
print(type(mark))
print(mark[0])
print(mark[1])
print(mark[3])
print(mark[4])
print(mark[5])
print(mark[-3]) #Negative index
print(mark[6-3]) #Positive index
print(mark[3]) #positive index
print(mark[len(mark)-3]) #positive index
if 4 in mark:
    print("Yes")
else:
    print("No")
# print("\n\n")

# same things applies for string as will!
if "thon" in "Python":
    print("Yes")
else:
    print("No")
# print("\n\n")

# printing to the perticular range
print(mark)
print(mark[:])
print(mark[1:-1])
print(mark[1:8:2])
print("\n\n")

# List Comprehension
lst = [i*i for i in range(12)]
print(lst)

lst1 = [ i*i for i in range(9) if i % 2==0]
print(lst1)
