# Add numbers between 1 to 100 which are divisible by 9 into a list
num_list = []

for i in range(1, 101):
    if i % 9 == 0:
        num_list.append(i)

# Read elements from the list
print("Elements in the list:")

for num in num_list:
    print(num, end=" ")