size = int(input("Enter size of array: "))
arr = []
print("Start entering elements of array, each element in a new line:")
for i in range(size):
    arr.append(int(input()))

for i in range(size):
    min_idx = i
    for j in range(i+1, size):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]

print("Sorted Array:")
print(" ".join(map(str, arr)))
