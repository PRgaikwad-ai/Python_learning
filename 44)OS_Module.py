# OS Module in python Day 46
import os
if (not os.path.exists("OS_Module")):
    os.mkdir("OS_Module")
for i in range(0, 100):
    os.mkdir(f"OS_Module/Day{i+1}")

import os
for i in range(0, 100):
    os.rename(f"OS_Module/Day{i+1}", f"OS_Module/Tutorial {i+1}")
