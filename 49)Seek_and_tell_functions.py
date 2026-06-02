# seek(), tell and other functions in python Day 51
# seek() funcation
with open('49)seek.txt', 'r') as f:
    print(type(f))
    f.seek(10)
    data = f.read(5)