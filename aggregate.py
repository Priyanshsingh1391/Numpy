import numpy as np

array = np.array([[1,2,3,4],
                  [6,7,8,9]])

print(np.sum(array))
print(np.mean(array))
print(np.std(array))
print(np.var(array))
print(np.median(array))
print(np.min(array))
print(np.max(array))
print(np.argmin(array)) #return the index of the min

print(np.sum(array, axis=0)) #coulumn sum
print(np.sum(array, axis=1)) #row sum