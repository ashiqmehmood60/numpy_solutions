import numpy as np
# 1D array Slicing f.t "ashiq mehmood"
array = [1,2,3,4,5]
array2 = [6,7,8,9,10]

# numpy_array=np.array(array)
# print(type(numpy_array))

#     #slicing and indexing
# print(numpy_array[0:1])
# print(numpy_array[0:4])
# print(numpy_array[:4])
# print(numpy_array[1:])
# print(numpy_array[0:])
# print(numpy_array[3:4])

#2D array slicing and indexing 
array2d = np.array([array,array2])
 #[[ 1  2  3  4  5]
#  [ 6  7  8  9 10]]
print(type(array2d))
print(array2d[0:1:1,0:1:1])
print(array2d[0:2:1,1:2:1])
print(array2d[1:2:1,1:3:1])
print(array2d[0:2:1,3:4:1])
