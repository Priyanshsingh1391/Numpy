import numpy as np

array = np.array([1,2,3])

print(array + 1)
print(array-2)
print(array*3)
print(array/4)
print(array ** 5)

print(np.sqrt(array))

radii = np.array([1,4,5,6])
#calculating area
print(np.pi*radii**2)


#element wise arithmetic
print('element wise arithmetic')

array1= np.array([1,2,3])
array2 = np.array([4,5,6])

print(array1 + array2)
print(array1 - array2)
print(array1 * array2)
print(array1 / array2)

# comparison operators
print('comparison operators')
scores = np.array([91,55,100,73,82,64])
print(scores==100)
print(scores>=70)

scores[scores<60]=0
print(scores)