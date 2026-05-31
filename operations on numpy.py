import numpy as np

arr = np.arange(10)
print("Original Array:")
print(arr)

new_arr = np.where(arr % 2 != 0, -1, arr)
print("\nArray after replacing odd numbers with -1:")
print(new_arr)

arr_2d = arr.reshape(2, 5)
print("\n2D Array with 2 rows:")
print(arr_2d)

even_sum = 0
for num in arr:
    if num % 2 == 0:
        even_sum += num

print("\nSum of all even numbers:", even_sum)