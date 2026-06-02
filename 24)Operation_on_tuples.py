# Operation on tuples day 25
forts = ("Raygadh", "Rajgadh", "Pratapgadh", "Purandar", "Torna", "Sinhgadh")
abc = list(forts)
abc.append("Tung")        #add items
abc.pop(2)                #remove items
abc[1] = "Sarasgadh"      #change items
forts = tuple(abc)
print(forts)

# Concatination of the two tuple
forts2 = ("Sudhagadh", "Koragadh", "Ghangadh", "Kothaligadh")
fort = forts + forts2
print(fort)

# count() methods
numbers = (45, 654, 231, 212, 123, 213, 134, 123, 243, 143)
# res = numbers.count(123)
# print("Count of 123 in numbers is: ", res)
print("Count of 123 in numbers is: ", numbers.count(123))

# Index() method
res = numbers.index(123, 5, 9)
print(res)
res = len(numbers)
print(res)
