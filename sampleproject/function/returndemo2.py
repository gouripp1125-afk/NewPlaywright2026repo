#2. Functions which return value:
#-------------------------------------------------
#These type of functions returns value from function.
 
#case 1: Write a function to return name of your cityname?
#Example:
 
def show_cityname(cityname):
    print ("Name of the City :",cityname)
 
show_cityname("Bangalore")
 
print("--------------------------")
 
def get_cityname(cityname):
    return cityname
 
v1=get_cityname("Dallas")
print(v1)
print("The capital city name :",v1)
print("the Metro City name :",v1)
print("The small and beatiful city in india:",v1)
 
#case 2: Write a function to return list of elements?
 
def show_list_elements():
    list=[10,20,30,40,50,60]
    for item in list:
        print(item, end="  ")
    print()
show_list_elements()
 
print("-------------------------")
 
def get_list_elements():
    list=[100,200,300,400,500,600]
    return list
 
elements =get_list_elements()
print(elements)
# read all Elements
for i in range(0,len(elements)):
    print(elements[i], end=" ")
print()
# find sum of Elements
sum=0
for i in range(0,len(elements)):
    sum=sum+elements[i]
print("Sum of All Eleemnts :",sum)
 
# Read First half of Eleemnts
j=0
while(j<len(elements)/2):
    print(elements[j])
    j=j+1
 