import numpy as np
#creating the program using numpy to calculate the cost function
# arra1=np.array([12,13,14])
# arra2=np.array([15,16,17])
# cost_function=1/3*np.sum((arra1-arra2)**2)
# print(cost_function)


# a=np.array([1,2,3,4,5])
# # result=np.where(a<3,a,-1)
# # print(result)
# result=np.where(a>2)
# print(result)
arr=np.array([1,2,3,4,8,9])
print(arr)
result=np.where((arr>2) & (arr<5),'between','outside')
print(result)
# zipped=zip(result[0],result[1])
# for i in zipped:
#     print(list(i))