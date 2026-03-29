import numpy as np

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

array = np.array(my_list)

array = array*2

print(array)

#0Dimensional array
arr = np.array('A')
print(arr.ndim)

#2 Dimensional array
arr1 = np.array([['A','B','C'],['D','E','F']])

print(arr1.ndim)


arr2 = np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                 [['J','K','L'],['M','N','O'],['P','Q','R']],
                 [['S','T','U'],['V','W','X'],['Y','Z',' ']]])

print(arr2[1,1,1])