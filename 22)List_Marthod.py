# List Method Day 23
l = [11, 45, 2, 4, 5, 6, 2, 9, 4]

#to add item
l.append(121)
print(l)

# Asendding Order
l.sort()
print(l)

# Decending order
l.sort(reverse=True)
print(l)

# List convert into reverse
l.reverse()
print(l)

# print the specific index value
print(l.index(45))

# Coutn the how many specific items in list
print(l.count(4))

# insert the the item any index position
l.insert(2, 456)
print(l)

# Extend mean mearge both list
m = [900, 100, 400, 700]
l.extend(m)
print(l)