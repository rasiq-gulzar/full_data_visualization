import numpy as np
# x=np.array([1,2,3,4,5],ndmin=2)
# print(x)

#how to convet a 1d array into 2d array for that we are adding newaxis to it
# a=np.array([1,2,3,4,5])
# print(a.shape)

# a2=a[np.newaxis,:] #we form one row and 5 columns
# a3=a[:,np.newaxis] #we form 5 rows and 1 column
# print(a2.shape)
# print(a2)
# print(a3)

# #how to convert 1d array into 2d array using np.expand_dims
# a=np.array([1,2,3,4,5])
# print(a.shape)
# b=np.expand_dims(a,axis=0) #we form one row and 5 columns
# c=np.expand_dims(a,axis=1) #we form 5 rows and 1 column
# print(b.shape)
# print(b)
# print(c.shape)
# print(c)
