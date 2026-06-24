l = list(map(int, input("Enter numbers: ").split()))

largest = -999999
second = -999999

for i in l:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second largest:", second)