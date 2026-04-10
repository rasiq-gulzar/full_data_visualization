import numpy as np
x=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(x.flatten())
np.save('newnpy.npy',x)

# # # a1=x.flatten()
# # # a1[0]=99
# # # print(x)
# # # print(a1)  df


# # a2=x.ravel()
# # a2[0]=99
# # print(x)
# # print(a2)  #what ravel() does here it not only chnages the index value of the a2 but also in the parent

# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# max_value=np.max(a)
# print(max_value)
# t=a.transpose()
# print(t)
# a2=np.array([[1,2,3],[4,5,6],[7,8,9]])
# a3=a @ a2
# print(a3)
# a4=np.transpose(a3)
# print(a4)


# import numpy as np

# 7. Array Manipulation
# arr1 = np.array([1, 2, 3])
# # arr2 = np.array([4, 5, 6])
# # print("Concatenated:", np.concatenate((arr1, arr2)))
# # print("Stacked:", np.vstack((arr1, arr2)))
# print("Cumulative Sum:", np.cumsum(arr1))


# arr = np.array([1, 2, 3, 4, 5])
# print("Array Operations:")
# print("Sum:", np.sum(arr))
# print("Cumulative Sum:", np.cumsum(arr))  #fibnocdie like sum gives
# # print("Sorted:", np.sort(arr))