# Python Dictionaries Day 33
#Accessing single values through by integer number or name
roll_no = int(input("enter your Roll Number: "))
dic = {
    341: "Pavan",
    143: "Pratiksha",
    111: "Gopal",
    222: "Kartik"
 } 
if roll_no in dic:
    print(dic[roll_no])
else:
    print("Roll number is no valid")

#Accessing single values through by .get()
roll_no = int(input("Enter your Roll Number: "))
dic = {
    341: "Pavan",
    143: "Pratiksha",
    111: "Gopal",
    222: "Kartik"
 }
print(dic.get(roll_no, "Roll number is not valid"))

# Accessing multiple values
info = {"name":"Nayan", "Age":24, "eligible":True}
print(info)
print(info.keys())          #accessing the keys
print(info.values())        #accessing the values
for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}")

# Accessing key values pair
infos = {"name":"Nayan", "Age":24, "eligible":True}
print(infos.items())
for keys, values in infos.items():
    print(f"The value corresponding to the key {keys} is {values}")