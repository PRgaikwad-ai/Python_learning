# Break and continue in python Day 19
# this is for continue
for p in range(12):
    if (p==8):
        continue
    print("5 X", p,"=", 5*p)

# This is for break
i = 0
while True:
    print(i)
    i=i+1
    if (i % 100 == 0):
        break
