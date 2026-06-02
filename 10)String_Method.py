# String Method on Python day 13
#upper() function
a = "pavan"
print(a.upper())
# lower() function
b =  "ABCDE"
print(b.lower())
# strip() 
rk="Radhe Krishn"
print(rk.strip())
# replace()
abd="silver spoon"
print(abd.replace("sp","m"))
# split()
str="Silver Spoon"
print(str.split())
# rstrip()
wb="Hello !!!"
print(wb.rstrip("!"))
# replace()
jd = "Mr.Laxman is a X-ray Technician"
print(jd.replace("X-ray Technician", "Manager"))
# split()
hf="Laxman Gaikwad"
print(hf.split(" "))
# capitalize()
js="where ARE yOU"
capstr=js.capitalize()
print(capstr)
# center()
str1="Welcome to the console"
str1cen=str1.center(50)
print(str1cen)
# count()
prati="I am a Ayurvedic Doctor"
pav=prati.count("a")
print(pav)
# endswith()
pratik="Welcome to the console !!!"
print(pratik.endswith("!!!"))
# find
ha="He's name is Dan. Dan is a honest man"
ka=ha.find("Dan")
print(ka)
# index()
# ka=ha.index("Daniel")
ka=ha.index("Dan")
print(ka)
# isalnum()
namrata="WelcomeToTheCollege"
"""namrata="Welcome To The College" #this statement print false"""
print(namrata.isalnum())
# isalpha()
hei="welcome"
print(hei.isalpha())
# islower()
hsi=ha.islower()
hsi1=hei.islower()
print(hsi)
print(hsi1)
# isprintable()
shiva="He miss you marry"
"""shiva="He miss you \n marry"    #\n is not printable this print false  """
print(shiva.isprintable())
# isspace()
str2="      "
print(str2.isspace())
# istitle()
str3="To kill a monkey bird"   #this print false
str4="To Kill A Monkey Bird"   #this print true
print(str3.istitle())
print(str4.istitle())
# isupper.()
print(str4.isupper())
str5="WELCOME"
print(str5.isupper())
# startwith()
str6="Python is a interpreter language"
print(str6.startswith("Python"))
print(str6.startswith("is"))
# swapcase()
str7="i AM FROM hINGOLI"
print(str7.swapcase())
# title()
str8="he's name is dan. Dan is a honest man"
print(str8.title())