#Raising custom errors in python Day 38 
a = int(input("Enter a value between 5 to 9: "))
if 5 > a or a > 9:
    raise ValueError("Value should between 5 to 9")