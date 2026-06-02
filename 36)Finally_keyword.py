# Finally keyword in python day 37
def func1():
    try:
        l = [5, 2, 3, 6, 8]
        i = int(input("Enter the index: "))
        print(l[i])
        return 1
    except:
        print("Invalid Input! (Some Error Occure)")
        return 0
    finally:
        print("I am always Executed")
x = func1()
print()