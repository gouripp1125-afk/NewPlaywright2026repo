#1. Write a program to display even numbers 100 to 50


for i in range (100,50):
    if(i % 2 == 0):
        print(i)

#While
i=100
    while(i>=50):
        if i % 2 == 0:
            print(i, end=" ")
        i -=1
