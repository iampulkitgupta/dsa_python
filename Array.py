from array import array

val = array('i', [1, 2, 3, 4, 5 ])
# print(val)
    
val.insert(0, 10)
val.append(100)

# for i in val:
#     print(i, end=', ')
    
# print('\n')
# print('-------------------------------')
    
copyArray = array(val.typecode, val)

# for i in copyArray:
#     print(i)
    
new_arr = array('i', [1, 2, 3, 4, 5, 6, 7, 8, 9])

abc = new_arr[::-1]

# print(abc)
# 
arr = array('i', [])

n = int(input("Enter the number of elements: "))
for i in range(n):
    arr.append(int(input("Enter the element: ")))
    
print(len(arr))
for i in arr:
    if arr.index(i) == len(arr) - 1:
        print(i)
    else:
        print(i, end= ', ')

