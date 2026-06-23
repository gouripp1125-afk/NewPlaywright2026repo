#Named Parameters in Python Function:
#--------------------------------------------------------------------
#Example:
def display_details(start,end=200,incr=10):
    print("Start Value:",start)
    print("End Value:",end)
    print("Increment Value:",incr)
 
display_details(5,25)
 
# Variable length of arguments: *args

#Example:
def addition(*args):
    sum=0
    for x in args:
        sum=sum+x
    print("Addition Result :",sum)
 
addition(10)
 
def show_students_names(*args):
    for name in args:
        print(name, end=" ")
 
show_students_names("Santosh","bharath","Akshay","Ganesh")
 