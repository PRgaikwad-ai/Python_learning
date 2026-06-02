# File IO in python Day 49

# reading a file 
f= open('47)myfile.txt', 'rb')
# print(f)
text = f.read()
print(text)
f.close()

# Writing to the file
f = open('47)myfile.txt', 'a')
f.write("This is a 'Chhatrapati Sambhaji Nagar")
f.close

# The with statement 
with open('47)myfile.txt', 'a') as f:
    f.write("Hay I am inside a with")
