# Function arguments Day 21
def average(a=9, b=5):
    print(f"The average of {a} & {b} is: ", (a+b)/2)
average(4, 6)
# average(6)
# average(b = 6)

# Default arguments:
def name(fname, mname = "Hector", lname = "Whatson"):
    print("Hello,", fname, mname, lname)
name("Amy", "Agrawal", "jain")

# Keyword Arguments:
def name(fname, mname, lname):
    print("Hello,", fname, mname, lname)
name(mname='Peter', lname="wesker", fname ="Jade")

# required Arguments:
def name(fname, mname, lname):
    print("Hello,", fname, mname, lname)
name("Peter", "Quill", "Alphonsa")

# Arbitrary argument:
def name(*name):
    print("Hello,", name[0], name[1], name[2])
name("James","Buchanan", "Barnes")

# kayword Arbitrary argument:
def name(**name):
    print("Hello,", name['fname'], name['mname'], name['lname'])
name(mname="James",lname="Buchanan", fname="Barnes")

def average(*numbers):
    sum = 0
    for i in numbers:
        sum = sum + 1
        return sum/ len(numbers)
c = average(5, 6, 7, 3)
print(c)
