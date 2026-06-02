# Exception Handling in python Day 36

try:
    a  = int(input("Enter the number: "))
    print(f"Multiplication table of {a} is: ")
    for i in range(1, 11):
        print(f"{a} X {i} = {a*i}")
except:
    print("Invalid Input!")
print("Some line of code after loop")