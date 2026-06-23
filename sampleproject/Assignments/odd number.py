# Add odd numbers from 40 to 20 into a list
odd_list = []

for i in range(40, 19, -1):
    if i % 2 != 0:
        odd_list.append(i)

# Read elements from list in reverse order
print("Elements in reverse order:")

for i in range(len(odd_list)-1, -1, -1):
    print(odd_list[i], end=" ")