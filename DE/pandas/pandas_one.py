import pandas as pd

#it is used for data manipulation and analysis like we do work with datasets
#some data structures in pandas are:
#series: it is a one-dimensional array like object containing a sequence of values and an index
#dataframe: it is a two-dimensional array like object containing rows and columns


# x={"name":'python',
#    "age":20,
#    "address":'delhi',
#    "phone":1234567890,
#    "origin":'india',
#    "prof":'language'}
# result=pd.Series(x)
# print(result)

#now for the datafrome we can use the following code
# data={
#     "address":["New York"],
#     "age": [30],
#     "name": ["John"]
#     }

# df=pd.DataFrame(data)
# print(df)

# xl=pd.read_excel('C:\\Users\\RASIK AHMAD DAR\\Downloads\\pandas_test.xlsx')
# y=pd.DataFrame(xl)
# # print(y)
# # y.info()
# print(y.shape)
# print(y.head(10))
# print(y.tail(5))
# df=pd.DataFrame(xl)
# print(df)
# print(df.isnull())
# df.fillna(123,inplace=True)
# print(df)