# Day 26 Shoutout on program
import time
Name = input("Enter you name: ")
ct = time.strftime("%I:%M %p")
h = int(time.strftime("%H"))
m = int(time.strftime("%M"))
s = int(time.strftime("%S"))
print(f"Current Time: ", ct)
if 6 <= h < 12:
    print(f"Good Morning My Dear {Name} the time is now {h}:{m}:{s}")
elif 12 <= h < 16:
    print(f"Good Afternoon My Dear {Name} the time is now {h}:{m}:{s}")
elif 16 <= h < 19:
    print(f"Good Evening My Dear {Name} the time is now {h}:{m}:{s}")
else:
    print(f"Good Night My Dear {Name} the time is now {h}:{m}:{s}")
