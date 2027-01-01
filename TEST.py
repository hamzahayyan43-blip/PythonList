for i in range(1,4):
    print("Tray:",i)
    for j in range(1,6):
        if j == 2:
            continue
        if j == 5:
            break
        print("Checking spot:",j)