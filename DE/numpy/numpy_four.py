import numpy as np
# a=np.arange(5)
# b=np.array(a,ndmin=3)
# print(a)
# print(b)
# r=b.reshape(1,5)
# print(r)
# print(r.flatten())  #this converts back into the 1d array

a=np.array([[1,2,3],[4,5,6],[11,11,11],[7,8,9]])
# sum1=np.sum(a[0])
# sum2=np.sum(a[1])
# if sum1>sum2:
#     print('the row one has greater sum i,e', sum1)
# else:
#     print('the row two has largest sum i,e', sum2)
max=np.max(a,axis=0)
print(max)
sum=np.sum(max)
print(sum)


