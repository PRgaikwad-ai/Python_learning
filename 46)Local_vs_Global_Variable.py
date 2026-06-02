# Local vs Global Variable in python Day 48
x = 2564 # Global Veriable
def my_function():
    y = 12564 #Local Variable
    print(y)
my_function()
print(x)

#Global Keywod
x = 2564 # Global Veriable
def my_function():
    global x
    x = 57676 #This will change the variable of the global varible x
    y = 12564 #Local Variable
my_function()
print(x)