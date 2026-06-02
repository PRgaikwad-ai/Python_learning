# While loop in python day 18
count = 5
while count:
    print(count, end=",")
    count = count -1
else:
    print("\nThe counter is zero")

# another one example
help = int(input("Enter the number: "))
while (help <= 16):
    print(help)
else:
    print("While loop range between 1 to 16")