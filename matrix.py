import numpy as np

array1=[1,3,5,7,9]
array2=[4,7,9,10,11]
array3=[11,12,13,14,15]

array = np.array([array1,array2,array3])
print(array)
#printing its shape 
print(array.shape)
#accessing different values 
print(array[2:3:1,1:3:1])
print(array[0:3:1,4:5:1])
#modifying values
array[1,4]=12
array[0,1]=0
print(array)