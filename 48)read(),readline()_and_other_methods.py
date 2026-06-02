# read(),readline() and other methods in python Day 50

# readlines() method
f = open('48)studentmarks.txt', 'r')
i = 0
while True:
    line = f.readline()
    if not line:
        break
    i = i+1
    m1 = line.split(",")[0]
    m2 = line.split(",")[1]
    m3 = line.split(",")[2]
    # marks = line.strip().split(",")
    # m1, m2, m3 = marks
    print(f"Marks of student  {i} in Maths is: {m1}")
    print(f"Marks of student  {i} in English is: {m2}")
    print(f"Marks of student  {i} in Science is: {m3} \n")