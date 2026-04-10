#how to get unique items from an array
import numpy as np
# a=np.array([1,2,3,4,5,1,2,3,4,5])
# print(np.unique(a))

#now from 2d array
# b=np.array([[1,2,3],[4,5,3],[1,2,6],[4,5,6]])
# print(np.unique(b, return_counts=True))

# #now from 3d array
# c=np.array([[[1,2,3],[4,5,6]],
#             [[1,2,3],[4,5,6]]])
# print(f"this is showing us to get the unique elemtents from an array:\n {np.unique(c, return_index=True, return_counts=True)}") #here the return_index will return the index of the unique elements and the 
# # print(np.unique(c,return_counts=True)) #return_counts will return the count of the unique elements like how maany times the unique elements 
# # are present or repeated in the array

#transpose in numpy
# a=np.arange(6).reshape(2,3)
# print(a)
# transpose=a.transpose()
# print(transpose.T)
# print(transpose)

#how to reversed the array
# a=np.array([1,2,3,4,5,6])
# print(a)
# reversed=np.flip(a)
# print(reversed)

#now reversed for 2d array
# b=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(b)
# reversed=np.flip(b[1]) #this will reverse the 2nd row only
# # # reversed=np.flip(b,axis=0)#this will reverse the rows only not the columns
# # reversed=np.flip(b,axis=1)#this will reverse the columns only not the rows
# reversed=np.flip(b[:,1]) #this will reverse the 2nd column only
# print(reversed)

# t=np.array([1,2,3,4,5,6,7,8,9])
# u=np.array([1,2,3,4,5,6,7,8,9])
# print(np.add(t,u)) #this will concatenate the two arrays
# print(np.sum([t,u])) #this will add the two arrays
# print(np.subtract(t,u)) #this will subtract the two arrays
# print(np.multiply(t,u)) #this will multiply the two arrays
# print(np.average([t,u])) #this will give the average of the two arrays
# print(np.mean([t,u])) #this will give the mean of the two arrays
# print(np.max([t,u])) #this will give the minimum value of the two arrays

# t=np.array([[1,2,3],[4,5,6],[7,8,9]])
# u=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(np.dot(t,u)) #this will give the dot product of the two arrays

# t=np.array([[1,1],[2,1]])
# u=np.array([[1,2],[3,4]])
# print(np.dot(t,u)) #this will give the dot product of the two arrays
x=np.array([1,2,3,4,5,6,7,8,9])
y=np.argmax(x)
z=x.reshape(3,3)
print(y)
