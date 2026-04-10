import numpy as np
# x=np.array(1)
# x=np.array([1,2,3,4,5]) #`1d array
# x=np.array([[1,2,3],[4,5,6]]) #2d array
# print(type(x)) #also called 0d array
# print(x)
# x=np.array([[[[1,2,3,4],
# [1,2,3,4]
# ]]]) #creating 3d containing 2d array
# print(x)
# x=np.array([[[1,2,3,4],[1,2,3,4]]]) #creating 3d containing 2d array
# print(x)

# x=np.array([[[[[1,2,3,4],[1,2,3,4],
#                [1,2,3,4],[1,2,3,4]],
#               [[1,2,3,4],[1,2,3,4],
#                [1,2,3,4],[1,2,3,4]]
#                ]]])

# print(x)#creating 5d containing 4d array
# print(x.ndim)

# a=np.array([1,2,3,4,5])
# print(a.shape)
# a[0]=10
# print(a)
# a=np.array([[1,2,3],[4,5,6]])
# if len(a.shape)==a.ndim:
#     print('true')
# else:
#     print('false')

# print(a.dtype)

# print(np.zeros((2,4)))
# print(np.empty(2))
# print(np.arange(10,50,5))

# print(np.linspace(1,10)) #9 numbers from 0 to 2
# print(np.empty((3,3)))
# y=np.zeros((2,2),dtype=int)

# x=np.array(y,ndmin=5)
# print(x)
# print(np.eye(6)) #it prints identity matrix
# y=np.array(np.eye(6),dtype=int)
# print(y)
# x=np.array(np.linspace(0,8,num=5),dtype=int)
# print(x)

#we can preform implementations on arrays using numpy
# x=np.array([4,6,5,2,1,3])
# t=np.sort(x)
# print(t)

#we can concenete two arrays
x=np.array([1,2,3])
y=np.array([4,5,6])
# z=np.concatenate((x,y))
# print(z)
# print(np.reshape(z,(3,2))) #reshaping the array like in rows and columns
print(np.multiply(x,y)) #it will multiply the elements of the array
