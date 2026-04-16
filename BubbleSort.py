def bubbleSort(a):
    n = len(a)
    while n > 1:
        for i in range(n-1):
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]            
        n = n - 1
    return a

arr = [32, 35, 21, 90, 11, 50]
print(f'Original Array is {arr}')
BS = bubbleSort(arr)
print(f'Sorted Array is {BS}')
