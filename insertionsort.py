def sort(arr):
    a = arr[:]

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

            a[j + 1] = key
    return a

print(sort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]))