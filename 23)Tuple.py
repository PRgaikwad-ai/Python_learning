# Tuple Day 24
village = ("Hiiwara", "Maherkheda", "Gugul Pimpri", "Valana", "Koyali", "Ashegaon")
print(type(village))
strint = ("Hiiwara", "Maherkheda", "Gugul Pimpri", "Valana", "Koyali", "Ashegaon", 564, 4684, 546, 567, 798)

# indexing the tuple
print(strint[5])
print(strint[8])
print(len(strint))
if 798 in strint:
    print("Yes 789 is present in strint")
else:
    print("No 789 is absent in strint")

# tuple can be slicing but create new tuple
strint2= strint[2:8]
print(strint2)