# Capitalize()
str1="programming language"
print(str1.capitalize())
 
# title
str2="programming language"
print(str2.title())
 
# lower
str3="WELCOME TO BANGALORE"
print(str3.lower())
 
# upper
str4="good morning to all"
print(str4.upper())
 
# replace
str5="It is a new palace"
print(str5.replace("is","was"))
 
# starts with
str1="Bangalore is a garden city of Karnataka"
print(str1.startswith("Bangalore"))
 
# ends With
str2="Bangalore is a garden city of Karnataka"
print(str2.endswith("Karnataka"))
 
#count
str3="Welcome Welcome welcome Welcome welcome"
print(str3.count("welcome"))
print(str3.count("Welcome"))
 
# find
str4="It is a new book, it is on the table"
print(str4.find("is"))
 
# rfind
str5="It is a new book, it is on the table"
print(str5.rfind("is"))
 
# index
str1="It is a new book, it is on the table"
print(str1.index("is"))
 
#rindex
str2="It is a new book, it is on the table"
print(str2.rindex("is"))
 
# isalnum() 
str3="abc123"
print(str3.isalnum())
 
# isalpha()
str4="welcome"
print(str4.isalpha())
 
# isdecimal()
str5="125"
print(str5.isdecimal())
 
# isdigit() 
str6="125"
print(str6.isdigit())
 
# islower() 
str7="morning"
print(str7.islower())
 
# isnumeric()
str8="125"
print(str8.isnumeric())
 
# isspace()
str9=" "
print(str9.isspace())
 
# istitle() 
str10="Python Program"
print(str10.istitle())
 
#isupper()
str11="JAVA"
print(str11.isupper())
 
str1="Mango Apple Grapes Ornage"
print(str1.split(" "))
 
# rsplit
str2="Apple,Mango,Ornage,Banana, Grapes"
print(str2.rsplit(","))
 
# zfill
str3="45"
print(str3.zfill(5))
 
# swapcase() 
str4="python PROGRAM"
print(str4.swapcase())
 
# len
str5="JAVA"
print(len(str5))
 
# lstrip
str6="     Java"
print("Before lstrip :",len(str6))
print("After lstrip:",len(str6.lstrip()))
 
# rstrip
str6="Java       "
print("Before rstrip :",len(str6))
print("After rstrip:",len(str6.rstrip()))