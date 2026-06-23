#Prabhakar sir approach: 
# 1. Programmatically add Even numbers 10 to 30 in to list and read Elements from List?
'''
step 1: make sure we can display numbers 10 to 30
Step 2: display Even numbers in between 10 to 30
Step 3: Create List and Add Each Even umbers into List
Step 4: Read Even numbers from List
'''
list=[]
for i in range(10,31):
    if(i % 2 ==0):
        list.append(i)
 
 
for item in list:
    print(item, end=" ")
 




# Add numbers between 1 to 100 which are divisible by 2, 4, and 6
list = []

for i in range(1, 101):
    if i % 2 == 0 and i % 4 == 0 and i % 6 == 0:
        list.append(i)

# Read elements from the list
print("Elements in the list:")

for num in list:
    print(num, end=" ")