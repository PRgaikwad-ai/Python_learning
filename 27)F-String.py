# F-string in python Day 28

letter = "Hey my name is {1} and I am form {0}"
Country = "India"
Name = "Pavan"
print(letter.format(Country, Name))
print(f"Hey my name is {Name} and i am form {Country}")

txt = " For only {Price:2f} Dollors!"
print(txt)
print(f"{2*30}")