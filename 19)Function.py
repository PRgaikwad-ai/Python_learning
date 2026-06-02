# Function in python Day 20
# a = int(input("Enter the 1st value: "))
# b = int(input("Enter the 2nd value: "))
def greater(a, b):
    if a>b:
        print(f"{a} is greater then {b}")
    elif a<b:
        print(f"{b} is greater then {a}")
    else:
        print(f"{a} is equal to {b}")
m = 7; z = 9
greater(m, z)

# another one example
print("\n")
def bionomial_square_formula(j, k):
    bio_squ_for = (j*j)+2*(j*k)+(k*k)
    print(bio_squ_for)
h = 56; n = 125
bionomial_square_formula(h, n)