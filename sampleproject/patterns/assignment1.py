for i in range(1, 6):
    if i == 1:
        times = 1
    elif i == 2:
        times = 2
    elif i == 3:
        times = 3
    elif i == 4:
        times = 4
    elif i == 5:
        times = 5
    else:
        times = i - 1

    for j in range(times):
        print(i, end=" ")
    print()