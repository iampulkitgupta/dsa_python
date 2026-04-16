def selectionSort(a):
    n = len(a)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if a[j] < a[min_index]:
                min_index = j
        a[i], a[min_index] = a[min_index], a[i]
    return a

arr = [56, 34, 29, 53, 67, 11]
print(f'Original Array is {arr}')
SS = selectionSort(arr)
print(f'Sorted Array is {SS}')