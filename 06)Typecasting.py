# Typecasting in python Day 9
# Python supporting a wide varite of functions or methods like: int(), float(), str(),
# ord(), hex(), oct(), tuple(), set(), list(), dict(), etc. for the type casting in pyhton. 

a = 1; b = 2
a ="1"; b = "2"
print(int(a) + int(b))

# Explicit typecasting:
string = "15"
number = 7
string_number = int(string) #throws an error if the string is not a valid integer
sum = number + string_number
print("The sum of the both the numbers is: ", sum)

#implicit typecasting
c = 5.6; d = 9
print(c + d)