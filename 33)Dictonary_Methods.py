# Dictonary Methods in python Day 34
ep1 = {121:64, 123:78, 125:98, 126:89, 128:69}
ep3 = {121:64, 123:78, 125:98, 126:89, 128:69}
ep2 = {122:56, 124:69, 127:72}
ep1.update(ep2)
ep1.clear()   #they create a empty set
ep2.pop(124)
ep3.popitem()   #Delete last item automatically
del ep1         #its show 'ep2' is not define
del ep2[127]      #it delete specific key item
print(ep1, ep2)