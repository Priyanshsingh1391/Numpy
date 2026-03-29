import numpy as np

rng = np.random.default_rng()

print(rng.integers(1,7))

print(rng.integers(1,7, size=(3,2))) #dimensions


print("seed")
rnp = np.random.default_rng(seed=1) # first and last will always be same each of the time
print(rnp.integers(1,7, size=(3,2)))


print('floating numbers')

print(np.random.uniform(-1,1, size=(3,2)))
 #suffle the array

rns = np.random.default_rng()
array4 = np.array([1,2,3,4,5])

rns.shuffle(array4)
print(array4)

fruits = np.array(["apple","orange","banana","coconut","pineapple"])
fruit = rns.choice(fruits)
fruitss = rns.choice(fruits, size=3)
print(fruit)
print(fruitss)

