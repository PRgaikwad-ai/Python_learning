# enumerate function in Python Day 42

fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits):
    print(index, fruit)

# enumerate function start from anywere
fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits):
    print(f"{index+1}: {fruit}")

# we can change the start index
fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit) #print(f"{index +1}: {fruit}")

# Loop over a tuple and print the index and value of each element
Colors = ('Red', 'Green', 'Blue', 'Orange')
for index, color in enumerate(Colors, start=5):
    print(f"{index}: {color}")

# loop over a string and print the index ad=nd value of each charecter
s = "Pavan"
for index, p in enumerate(s, start=1):
    print(f"{index}: {p}", end=" ")